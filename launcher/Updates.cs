using System;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Net;
using System.Net.Http;
using System.Reflection;
using System.Security.Cryptography;
using System.Text.RegularExpressions;
using System.Threading.Tasks;
using System.Windows;
using System.Windows.Controls;

namespace Castaway {
    internal sealed partial class Launcher {
        const string Repository = "oocellott/CastawayRecomp";
        static readonly Version CurrentVersion = Version.Parse(Assembly.GetExecutingAssembly().GetName().Version.ToString(3));

        internal sealed class Release {
            public string tag_name { get; set; }
            public bool prerelease { get; set; }
            public bool draft { get; set; }
            public ReleaseAsset[] assets { get; set; }
        }
        internal sealed class ReleaseAsset {
            public string name { get; set; }
            public string digest { get; set; }
            public string browser_download_url { get; set; }
            public long size { get; set; }
        }

        static ReleaseAsset InstallerAsset(Release release) {
            if (Stable(release) == null || release.tag_name != "v" + Stable(release)) return null;
            string url = "https://github.com/" + Repository + "/releases/download/" + release.tag_name + "/Castaway-Setup.exe";
            return (release.assets ?? new ReleaseAsset[0]).FirstOrDefault(a => a != null &&
                a.name == "Castaway-Setup.exe" && a.browser_download_url == url &&
                a.size > 0 && a.size <= 128L * 1024 * 1024 &&
                Regex.IsMatch(a.digest ?? "", @"\Asha256:[0-9a-fA-F]{64}\z"));
        }

        static bool DownloadHost(Uri uri) {
            return uri != null && uri.Scheme == Uri.UriSchemeHttps && uri.IsDefaultPort &&
                String.IsNullOrEmpty(uri.UserInfo) && (uri.Host == "github.com" ||
                uri.Host == "release-assets.githubusercontent.com" || uri.Host == "objects.githubusercontent.com");
        }

        async Task InstallUpdate(Release release) {
            var asset = InstallerAsset(release);
            if (!installed || asset == null) {
                Dialog("Atualização", "Esta instalação precisa de um instalador oficial com SHA-256 publicado.",
                    "Ver versão", delegate { OpenReleases(release.tag_name); });
                return;
            }
            Dialog("Baixando atualização", "Aguarde a verificação do instalador.");
            int id = dialogId;
            string file = null;
            try {
                string folder = Path.Combine(work, "updates", Guid.NewGuid().ToString("N"));
                PathGuard.EnsureDirectory(folder);
                file = Path.Combine(folder, "Castaway-Setup.exe");
                using (var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false, UseCookies = false })) {
                    http.Timeout = TimeSpan.FromMinutes(10);
                    http.DefaultRequestHeaders.UserAgent.ParseAdd("CastawayRecomp/" + CurrentVersion);
                    Uri url = new Uri(asset.browser_download_url);
                    HttpResponseMessage response = null;
                    try {
                        for (int i = 0; i < 5; i++) {
                            if (!DownloadHost(url)) throw new IOException("Destino de download recusado.");
                            response = await http.GetAsync(url, HttpCompletionOption.ResponseHeadersRead);
                            if ((int)response.StatusCode >= 300 && (int)response.StatusCode < 400) {
                                var location = response.Headers.Location;
                                response.Dispose(); response = null;
                                if (location == null) throw new IOException("Redirecionamento inválido.");
                                url = new Uri(url, location);
                                continue;
                            }
                            break;
                        }
                        if (response == null || !response.IsSuccessStatusCode) throw new IOException("Download indisponível.");
                        using (var input = await response.Content.ReadAsStreamAsync())
                        using (var output = new FileStream(file, FileMode.CreateNew, FileAccess.Write, FileShare.None)) {
                            byte[] buffer = new byte[65536];
                            long total = 0;
                            int count;
                            while ((count = await input.ReadAsync(buffer, 0, buffer.Length)) != 0) {
                                if (id != dialogId) return;
                                total += count;
                                if (total > asset.size) throw new IOException("Download maior que o esperado.");
                                await output.WriteAsync(buffer, 0, count);
                                Get<TextBlock>("Message").Text = "Baixando " + (100 * total / asset.size) + "%";
                            }
                            if (total != asset.size) throw new IOException("Download incompleto.");
                        }
                    } finally { if (response != null) response.Dispose(); }
                }
                PathGuard.CheckFile(file);
                using (var sha = SHA256.Create())
                using (var input = File.OpenRead(file)) {
                    string digest = "sha256:" + BitConverter.ToString(sha.ComputeHash(input)).Replace("-", "").ToLowerInvariant();
                    if (!String.Equals(digest, asset.digest, StringComparison.OrdinalIgnoreCase)) throw new IOException("SHA-256 divergente.");
                }
                if (id != dialogId) return;
                string root = Directory.GetParent(project.TrimEnd(Path.DirectorySeparatorChar)).FullName;
                Process.Start(new ProcessStartInfo(file, "--update \"" + root + "\"") { UseShellExecute = false });
                Close(); // O instalador aguarda o launcher liberar o mutex.
            } catch (Exception ex) {
                if (id == dialogId) Dialog("Atualização interrompida", ex.Message + "\nSua instalação foi preservada.",
                    "Ver versão", delegate { OpenReleases(release.tag_name); });
            }
        }

        static Version Stable(Release release) {
            Version version;
            if (release == null || release.draft || release.prerelease ||
                !Regex.IsMatch(release.tag_name ?? "", @"\Av?[0-9]{1,5}\.[0-9]{1,5}\.[0-9]{1,5}\z") ||
                !Version.TryParse(release.tag_name.TrimStart('v'), out version))
                return null;
            return version;
        }

        void OpenReleases(string tag) {
            try {
                string url = "https://github.com/" + Repository + "/releases" + (tag == null ? "" : "/tag/" + tag);
                Process.Start(new ProcessStartInfo(url) { UseShellExecute = true });
            } catch {
                Dialog("Abrir no navegador", "Acesse github.com/" + Repository + "/releases");
            }
        }

        async Task CheckUpdates() {
            if (busy || modal.IsVisible) return;
            Dialog("Atualizações", "Versão instalada  •  " + CurrentVersion + "\nConsultando o GitHub…");
            int id = dialogId;
            string error = "Não foi possível consultar o GitHub agora. Confira a conexão e tente novamente.";
            try {
                ServicePointManager.SecurityProtocol = SecurityProtocolType.Tls12;
                using (var http = new HttpClient(new HttpClientHandler { AllowAutoRedirect = false, UseCookies = false })) {
                    http.Timeout = TimeSpan.FromSeconds(10);
                    http.MaxResponseContentBufferSize = 1024 * 1024;
                    http.DefaultRequestHeaders.UserAgent.ParseAdd("CastawayRecomp/" + CurrentVersion);
                    http.DefaultRequestHeaders.Accept.ParseAdd("application/vnd.github+json");
                    using (var response = await http.GetAsync("https://api.github.com/repos/" + Repository + "/releases/latest")) {
                        if (id != dialogId) return;
                        if (response.IsSuccessStatusCode) {
                            var data = json.Deserialize<Release>(await response.Content.ReadAsStringAsync());
                            if (id != dialogId) return;
                            var remote = Stable(data);
                            if (remote != null && !ProjectVersions.IsLegacy(remote) && remote > CurrentVersion) {
                                if (installed && InstallerAsset(data) != null) {
                                    Dialog("Atualização disponível", "Versão instalada  •  " + CurrentVersion
                                        + "\nVersão disponível  •  " + remote
                                        + "\n\nBaixe e instale pelo launcher. Seus saves e configurações serão preservados.",
                                        "Baixar e instalar", async delegate { await InstallUpdate(data); });
                                    return;
                                }
                                Dialog("Atualização disponível", "Versão instalada  •  " + CurrentVersion +
                                    "\nVersão disponível  •  " + remote + "\n\nBaixe o Castaway-Setup.exe no GitHub, feche o launcher e execute o instalador. Seus saves e configurações serão mantidos.",
                                    "Ver versão no GitHub", delegate { OpenReleases(data.tag_name); });
                                return;
                            }
                            if (remote != null && ProjectVersions.IsLegacy(remote)) {
                                error = "O GitHub está exibindo uma versão da numeração antiga. Confira a página de versões.";
                            } else if (remote != null) {
                                Dialog("Tudo atualizado", "Você está usando a versão " + CurrentVersion + ". Não há uma versão estável mais recente.");
                                return;
                            }
                            error = "A versão publicada não segue o formato esperado. Confira a página do projeto.";
                        } else if (response.StatusCode == HttpStatusCode.NotFound) {
                            error = "Ainda não há uma versão pública disponível para consulta.";
                        } else if ((int)response.StatusCode == 429 || response.StatusCode == HttpStatusCode.Forbidden) {
                            error = "O GitHub limitou as consultas. Tente novamente mais tarde.";
                        }
                    }
                }
            } catch (Exception) { /* O jogo continua disponível offline. */ }
            if (id == dialogId) Dialog("Atualizações", "Versão instalada  •  " + CurrentVersion + "\n\n" + error,
                "Ver versões no GitHub", delegate { OpenReleases(null); });
        }
    }
}
