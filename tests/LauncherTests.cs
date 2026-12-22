using System;
using System.IO;
using System.Threading.Tasks;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Media;
using System.Windows.Media.Imaging;

namespace Castaway {
    internal sealed partial class Launcher {
        void Check(bool ok, string detail) {
            if (!ok) throw new InvalidOperationException(detail);
        }

        void Capture(string file) {
            var size = new Size(1040,650);
            ui.Measure(size);
            ui.Arrange(new Rect(size));
            ui.UpdateLayout();
            var pixels = new RenderTargetBitmap(1040,650,96,96,PixelFormats.Pbgra32);
            pixels.Render(ui);
            var png = new PngBitmapEncoder();
            png.Frames.Add(BitmapFrame.Create(pixels));
            using (var output = File.Create(file)) png.Save(output);
        }

        int RunTests(Application app, string[] args) {
            string preview = args[0];
            Check(Get<TextBlock>("LauncherVersion").Text == "v" + CurrentVersion, "Versão visível");
            Check(Stable(json.Deserialize<Release>("{\"tag_name\":\"v1.10.0\"}")) > new Version(1,9,0), "Ordem numérica");
            Check(Stable(new Release { tag_name="v" + CurrentVersion }) == CurrentVersion, "Versão instalada");
            Check(Stable(new Release { tag_name="v9.0.0", prerelease=true }) == null, "Prévia");
            Check(Stable(new Release { tag_name="v9.0.0", draft=true }) == null, "Rascunho");
            Check(Stable(new Release { tag_name="v1.2.3/other" }) == null, "Tag inválida");
            Check(ProjectVersions.IsLegacy(new Version(1,2,2)) && ProjectVersions.IsLegacy(new Version(1,1,0,0)) &&
                !ProjectVersions.IsLegacy(new Version(1,0,0)) && !ProjectVersions.IsLegacy(new Version(1,2,3)),
                "Numeração histórica");
            var asset = new ReleaseAsset {
                name="Castaway-Setup.exe", size=1024, digest="sha256:" + new string('a', 64),
                browser_download_url="https://github.com/" + Repository + "/releases/download/v1.2.3/Castaway-Setup.exe"
            };
            var release = new Release { tag_name="v1.2.3", assets=new[] { asset } };
            Check(InstallerAsset(release) == asset, "Instalador oficial");
            asset.digest = "sha256:123";
            Check(InstallerAsset(release) == null, "Digest inválido");
            asset.digest = "sha256:" + new string('a', 64);
            asset.browser_download_url = "https://example.com/Castaway-Setup.exe";
            Check(InstallerAsset(release) == null, "Origem inválida");
            Check(!DownloadHost(new Uri("http://github.com/")) &&
                !DownloadHost(new Uri("https://github.com.example.com/")) &&
                DownloadHost(new Uri("https://release-assets.githubusercontent.com/")), "Redirecionamento");
            Check(Command(true).Arguments.Contains("-Action Prepare"), "Primeira compilação");
            Check(ScaleValue()==1 && !Full && !Get<RadioButton>("Future").IsEnabled, "Valores iniciais");
            Check(!Command().Arguments.Contains("-TelaCheia") && Command().CreateNoWindow, "Janela");
            Check(Get<RadioButton>("Brazil").IsChecked == true && LanguageCode == "pt-BR", "Idioma inicial");
            Check(json.Deserialize<Preferences>("{\"escala\":2}").idioma == "pt-BR", "Preferências anteriores");
            Capture(preview);
            foreach (var option in new[] { new[] {"English","en-US"}, new[] {"Portugal","pt-PT"}, new[] {"Brazil","pt-BR"} }) {
                Get<RadioButton>(option[0]).IsChecked = true;
                Check(Command().Arguments.Contains("-Idioma " + option[1]), "Comando de idioma");
                Check(Read<Preferences>(settingsFile).idioma == option[1], "Idioma salvo");
            }
            for (int n=2;n<=4;n++) {
                scales[n-1].IsChecked = true;
                Check(Command().Arguments.Contains("-Escala " + n), "Escala");
            }
            scales[1].IsChecked = true;
            Get<RadioButton>("Fullscreen").IsChecked = true;
            var prefs = Read<Preferences>(settingsFile);
            Check(prefs.escala == 2 && prefs.telaCheia && prefs.idioma == "pt-BR" && Command().Arguments.Contains("-TelaCheia"), "Persistência");
            Capture(Path.ChangeExtension(preview,"full.png"));
            Get<Button>("Controls").RaiseEvent(new RoutedEventArgs(Button.ClickEvent));
            Check(modal.Visibility == Visibility.Visible, "Controles");
            Capture(Path.ChangeExtension(preview,"keys.png"));
            Back();
            Check(modal.Visibility == Visibility.Collapsed, "Voltar");
            if (args.Length < 2) return 0;
            Check(File.Exists(IsoPath()), "ISO ausente");
            Get<RadioButton>("Windowed").IsChecked = true;
            Loaded += async delegate {
                int code = 0;
                try {
                    var game = Play();
                    Check(busy && !play.IsEnabled, "Início");
                    await game;
                    Check(!busy && play.IsEnabled && modal.Visibility != Visibility.Visible, "Retorno do jogo");
                } catch (Exception err) {
                    File.WriteAllText(Path.ChangeExtension(preview,"failure.txt"), err.ToString() + "\n" + Get<TextBlock>("Message").Text);
                    code = 2;
                }
                app.Shutdown(code);
            };
            return app.Run(this);
        }
    }
}
