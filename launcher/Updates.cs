using System;
using System.Diagnostics;
using System.Net;
using System.Net.Http;
using System.Reflection;
using System.Text.RegularExpressions;
using System.Threading.Tasks;
using System.Windows;

namespace Castaway {
    internal sealed partial class Launcher {
        const string Repository = "oocellott/CastawayRecomp";
        static readonly Version CurrentVersion = Version.Parse(Assembly.GetExecutingAssembly().GetName().Version.ToString(3));

        internal sealed class Release {
            public string tag_name { get; set; }
            public bool prerelease { get; set; }
            public bool draft { get; set; }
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
                            if (remote != null && remote > CurrentVersion) {
                                Dialog("Atualização disponível", "Versão instalada  •  " + CurrentVersion +
                                    "\nVersão disponível  •  " + remote + "\n\nBaixe o Castaway-Setup.exe no GitHub, feche o launcher e execute o instalador. Seus saves e configurações serão mantidos.",
                                    "Ver versão no GitHub", delegate { OpenReleases(data.tag_name); });
                                return;
                            }
                            if (remote != null) {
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
