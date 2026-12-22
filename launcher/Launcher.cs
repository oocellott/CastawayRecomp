using System;
using System.Diagnostics;
using System.IO;
using System.Reflection;
using System.Security.Cryptography;
using System.Text;
using System.Threading;
using System.Threading.Tasks;
using System.Web.Script.Serialization;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Input;
using System.Windows.Markup;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using Microsoft.Win32;

[assembly: AssemblyTitle("Castaway Recomp")]
[assembly: AssemblyProduct("Castaway Recomp")]

namespace Castaway {
    internal sealed class Preferences {
        public int escala { get; set; }
        public bool telaCheia { get; set; }
        public string idioma { get; set; }
        public Preferences() { escala = 1; idioma = "pt-BR"; }
    }

    internal sealed class Installation {
        public string iso { get; set; }
    }

    internal sealed partial class Launcher : Window {
        readonly string project = AppDomain.CurrentDomain.BaseDirectory;
        readonly string work;
        readonly string script;
        readonly string settingsFile;
        readonly bool installed;
        readonly Viewbox ui;
        readonly RadioButton[] scales = new RadioButton[4];
        readonly Button play, disc;
        readonly Grid modal;
        readonly TextBlock caption;
        readonly JavaScriptSerializer json = new JavaScriptSerializer();
        string selectedIso;
        bool busy, mustSave;
        Action confirmAction;
        int dialogId;
        IInputElement lastFocus;

        T Get<T>(string name) where T : FrameworkElement {
            return (T)ui.FindName(name);
        }

        static Stream Resource(string name) {
            return Assembly.GetExecutingAssembly().GetManifestResourceStream(name);
        }

        static void VerifyPayload(string project, bool installed) {
            using (var stream = Resource("Payload.sha256"))
            using (var reader = new StreamReader(stream, Encoding.UTF8)) {
                string line;
                while ((line = reader.ReadLine()) != null) {
                    var parts = line.Split('|');
                    if (parts.Length != 2) throw new InvalidDataException("Manifesto do launcher inválido.");
                    string relative = !installed && parts[1] == "scripts/PathGuard.cs" ? "launcher/PathGuard.cs" : parts[1];
                    string path = Path.Combine(project, relative.Replace('/', Path.DirectorySeparatorChar));
                    using (var sha = SHA256.Create())
                    using (var file = File.OpenRead(path)) {
                        string actual = BitConverter.ToString(sha.ComputeHash(file)).Replace("-", "");
                        if (!String.Equals(actual, parts[0], StringComparison.OrdinalIgnoreCase))
                            throw new InvalidDataException("Arquivo do launcher alterado: " + parts[1] + ". Reinstale o launcher.");
                    }
                }
            }
        }

        public Launcher() {
            PathGuard.CheckDirectory(project);
            installed = File.Exists(Path.Combine(project,"installed.txt"));
            var folder = new DirectoryInfo(project);
            if (installed) {
                PathGuard.CheckTree(project);
                work = Path.Combine(folder.Parent.FullName,"local-seguro");
            } else {
                foreach (string part in new[] { "scripts", "config", "idiomas", "launcher" })
                    PathGuard.CheckTree(Path.Combine(project, part));
                work = Path.Combine(project, "local-seguro");
            }
            VerifyPayload(project, installed);
            PathGuard.EnsureDirectory(work);
            PathGuard.CheckDirectory(work);
            script = Path.Combine(project, @"scripts\castaway.ps1");
            settingsFile = Path.Combine(work, "launcher.local.json");
#if LAUNCHER_TEST
            settingsFile = Path.Combine(work, "runs", "launcher-" + Guid.NewGuid().ToString("N"), "prefs.json");
#endif
            Title = "Castaway Recomp";
            WindowStyle = WindowStyle.None;
            ResizeMode = ResizeMode.NoResize;
            WindowStartupLocation = WindowStartupLocation.CenterScreen;
            Background = new SolidColorBrush(Color.FromRgb(3,35,40));
            FontFamily = new FontFamily("Segoe UI");
            var area = SystemParameters.WorkArea;
            double size = Math.Min(1, Math.Min((area.Width - 16)/1040, (area.Height - 16)/650));
            Width = 1040 * size;
            Height = 650 * size;
            using (var source = Resource("Launcher.xaml")) {
                ui = (Viewbox)XamlReader.Load(source);
            }
            Content = ui;
            using (var file = Resource("Ilha.png")) {
                var image = new BitmapImage();
                image.BeginInit();
                image.CacheOption = BitmapCacheOption.OnLoad;
                image.StreamSource = file;
                image.EndInit();
                image.Freeze();
                Get<Image>("Island").Source = image;
            }
            play = Get<Button>("Play");
            disc = Get<Button>("Disc");
            modal = Get<Grid>("Shade");
            caption = Get<TextBlock>("PlayText");

            var prefs = Read<Preferences>(settingsFile);
            if (prefs.escala < 1 || prefs.escala > 4) prefs.escala = 1;
            for (int i=0; i<scales.Length; i++) scales[i] = Get<RadioButton>("Scale" + (i+1));
            scales[prefs.escala-1].IsChecked = true;
            Get<RadioButton>(prefs.telaCheia ? "Fullscreen" : "Windowed").IsChecked = true;
            Get<RadioButton>(prefs.idioma == "en-US" ? "English" : prefs.idioma == "pt-PT" ? "Portugal" : "Brazil").IsChecked = true;
            SetHint();
            foreach (string id in new[] { "Brazil", "Portugal", "English" }) Get<RadioButton>(id).Checked += Changed;
            foreach (var item in scales) item.Checked += Changed;
            Get<RadioButton>("Windowed").Checked += Changed;
            Get<RadioButton>("Fullscreen").Checked += Changed;

            Get<System.Windows.Shapes.Rectangle>("DragArea").MouseLeftButtonDown += delegate {
                if (Mouse.LeftButton == MouseButtonState.Pressed) DragMove();
            };
            Get<Button>("Minimize").Click += delegate { WindowState = WindowState.Minimized; };
            Get<Button>("Quit").Click += delegate { Close(); };
            Get<Button>("Controls").Click += delegate { Dialog("Controles padrão", null); };
            Get<TextBlock>("LauncherVersion").Text = "v" + CurrentVersion;
            Get<Button>("Updates").ToolTip = "Castaway Recomp v" + CurrentVersion + " • GitHub Releases";
            Get<Button>("Updates").Click += async delegate { await CheckUpdates(); };
            Get<Button>("Confirm").Click += delegate {
                var action = confirmAction;
                Back();
                if (action != null) action();
            };
            Get<Button>("Back").Click += delegate { Back(); };
            disc.Click += delegate { ChooseIso(); };
            play.Click += async delegate { await Play(); };
            PreviewKeyDown += (s,e) => {
                if (e.Key == Key.Escape && modal.IsVisible) { Back(); e.Handled = true; }
                else if (e.Key == Key.F1 && !busy && !modal.IsVisible) { Dialog("Controles padrão", null); e.Handled = true; }
            };
            Closing += (s,e) => {
                if (busy) { e.Cancel = true; WindowState = WindowState.Minimized; }
            };
            Activated += delegate { if (!busy) RefreshDisc(); };
            RefreshDisc();
        }

        T Read<T>(string file) where T : class, new() {
            if (File.Exists(file)) {
                PathGuard.CheckFile(file);
                try { return json.Deserialize<T>(File.ReadAllText(file)) ?? new T(); }
                catch (Exception) { /* Preferências inválidas não impedem a abertura da janela. */ }
            }
            return new T();
        }

        int ScaleValue() {
            return Array.FindIndex(scales, r => r.IsChecked == true) + 1;
        }

        bool Full { get { return Get<RadioButton>("Fullscreen").IsChecked == true; } }
        string LanguageCode {
            get {
                if (Get<RadioButton>("English").IsChecked == true) return "en-US";
                return Get<RadioButton>("Portugal").IsChecked == true ? "pt-PT" : "pt-BR";
            }
        }

        void SetHint() {
            string[] hints = { "", "Nativa", "2× por eixo", "3× por eixo", "4× por eixo" };
            Get<TextBlock>("ScaleHint").Text = hints[ScaleValue()];
            Get<TextBlock>("LanguageHint").Text = LanguageCode == "pt-BR" ? "Em revisão" :
                LanguageCode == "pt-PT" ? "Parcial" : "Original";
        }

        void Changed(object sender, RoutedEventArgs args) {
            SetHint();
            mustSave = true;
            SaveSettings();
        }

        void SaveSettings() {
            if (!mustSave) return;
            var temp = settingsFile + "." + Guid.NewGuid().ToString("N") + ".tmp";
            try {
                PathGuard.EnsureDirectory(Path.GetDirectoryName(settingsFile));
                if (File.Exists(settingsFile)) PathGuard.CheckFile(settingsFile);
                File.WriteAllText(temp, json.Serialize(new Preferences { escala = ScaleValue(), telaCheia = Full, idioma = LanguageCode }));
                if (File.Exists(settingsFile)) File.Replace(temp, settingsFile, null);
                else File.Move(temp, settingsFile);
                mustSave = false;
            } catch (Exception) {
                try { File.Delete(temp); } catch (Exception) {}
                Dialog("Preferências", "Não foi possível gravar suas escolhas na pasta de trabalho. Elas continuam válidas para esta partida.");
            }
        }

        string IsoPath() {
            return selectedIso ?? Read<Installation>(Path.Combine(work, "castaway.local.json")).iso;
        }

        void RefreshDisc() {
            string path = IsoPath();
            bool found = File.Exists(path);
            Get<TextBlock>("DiscCaption").Text = found ? "ISO localizada" : "Localizar a ISO";
            Get<System.Windows.Shapes.Ellipse>("DiscDot").Fill = new SolidColorBrush(found ? Color.FromRgb(109,234,170) : Color.FromRgb(255,197,95));
            disc.ToolTip = found ? path + "\nClique para escolher outro arquivo." : "Selecione sua ISO do jogo para continuar.";
        }

        bool ChooseIso() {
            var picker = new OpenFileDialog {
                Title = "Localizar a ISO de The Sims 2: Castaway", Filter = "Imagem de disco (*.iso)|*.iso",
                CheckFileExists = true, Multiselect = false
            };
            if (picker.ShowDialog(this) != true) return false;
            selectedIso = picker.FileName;
            RefreshDisc();
            return true;
        }

        void Dialog(string title, string message, string label = null, Action action = null) {
            dialogId++;
            confirmAction = action;
            Get<Button>("Confirm").Content = label;
            Get<Button>("Confirm").Visibility = action == null ? Visibility.Collapsed : Visibility.Visible;
            if (!modal.IsVisible) lastFocus = Keyboard.FocusedElement;
            Get<TextBlock>("DialogTitle").Text = title;
            Get<StackPanel>("Bindings").Visibility = message == null ? Visibility.Visible : Visibility.Collapsed;
            var body = Get<TextBlock>("Message");
            body.Text = message ?? "";
            body.Visibility = message != null ? Visibility.Visible : Visibility.Collapsed;
            modal.Visibility = Visibility.Visible;
            play.IsDefault = false;
            Get<Button>("Back").Focus();
        }

        void Back() {
            dialogId++;
            confirmAction = null;
            modal.Visibility = Visibility.Collapsed;
            play.IsDefault = true;
            if (lastFocus != null) Keyboard.Focus(lastFocus);
        }

        void Busy(bool value) {
            busy = value;
            play.IsEnabled = disc.IsEnabled = Get<StackPanel>("Settings").IsEnabled = !value;
            Get<Button>("Controls").IsEnabled = !value;
            Get<Button>("Updates").IsEnabled = !value;
            Get<System.Windows.Shapes.Path>("PlayIcon").Visibility = value ? Visibility.Collapsed : Visibility.Visible;
            caption.Text = value ? "Iniciando…" : "Jogar";
        }

        ProcessStartInfo Command(bool prepare = false) {
            // Caminhos de arquivos do Windows não podem conter aspas. Nenhum parâmetro passa pelo cmd.
            string action = prepare ? "Prepare" : "Play";
#if LAUNCHER_TEST
            if (!prepare) action = "WindowTest -Frames 150 -Leitura Iso";
#endif
            string args = "-NoLogo -NonInteractive -NoProfile -ExecutionPolicy Bypass -File \"" + script + "\" -Action " + action
                + " -Escala " + ScaleValue() + " -Idioma " + LanguageCode + (Full ? " -TelaCheia" : "");
            args += " -WorkDir \"" + work + "\"";
            if (selectedIso != null) args += " -Iso \"" + selectedIso + "\"";
            return new ProcessStartInfo {
                FileName = Path.Combine(Environment.SystemDirectory, @"WindowsPowerShell\v1.0\powershell.exe"),
                Arguments = args, WorkingDirectory = project, UseShellExecute = false, CreateNoWindow = true,
                RedirectStandardOutput = true, RedirectStandardError = true,
                StandardOutputEncoding = Encoding.UTF8, StandardErrorEncoding = Encoding.UTF8
            };
        }

        bool RuntimePatchCurrent() {
            try {
                string stamp = Path.Combine(work, "runtime-patch.sha256");
                if (!File.Exists(stamp)) return false;
                PathGuard.CheckFile(stamp);
                using (var sha = SHA256.Create())
                using (var file = File.OpenRead(Path.Combine(project, "scripts", "runtime.py"))) {
                    string actual = BitConverter.ToString(sha.ComputeHash(file)).Replace("-", "");
                    return String.Equals(File.ReadAllText(stamp).Trim(), actual, StringComparison.OrdinalIgnoreCase);
                }
            } catch (Exception) { return false; }
        }

        async Task Play(bool prepare = false) {
            if (busy || modal.IsVisible) return;
            try {
                if (installed) {
                    PathGuard.CheckTree(project);
                } else {
                    foreach (string part in new[] { "scripts", "config", "idiomas", "launcher" })
                        PathGuard.CheckTree(Path.Combine(project, part));
                }
                VerifyPayload(project, installed);
                PathGuard.CheckDirectory(work);
            } catch (Exception ex) {
                Dialog("Pasta recusada", "Não foi possível validar os arquivos locais.\n" + ex.Message);
                return;
            }
            if (!File.Exists(IsoPath()) && !ChooseIso()) return;
            if (!File.Exists(script)) {
                Dialog("Instalação incompleta", "Reinstale o launcher para restaurar a pasta scripts.");
                return;
            }
            if (!prepare && (!RuntimePatchCurrent() || !File.Exists(Path.Combine(work, @"ps2-native-recomp-main\build\native-castaway\ps2run.exe")) ||
                !File.Exists(Path.Combine(work, @"ps2-native-recomp-main\games\castaway\disc\SLUS_216.64")) ||
                File.Exists(Path.Combine(work, "preparando.lock")))) {
                Dialog("Preparar o jogo", "O launcher precisa preparar ou atualizar a compilação local. Ele verifica sua ISO USA/Canada e usa as ferramentas disponíveis, baixando as que faltarem. Isso pode levar vários minutos. A ISO e seus saves permanecem no seu PC.",
                    "Preparar o jogo", async delegate { await Play(true); });
                return;
            }
            string problem = null;
            bool needsRepair = false;
            var recent = new StringBuilder();
            Busy(true);
            var progress = Get<ProgressBar>("CompileProgress");
            progress.Value = 0;
            progress.Visibility = prepare ? Visibility.Visible : Visibility.Collapsed;
            try {
                using (var process = new Process { StartInfo = Command(prepare) }) {
                    DataReceivedEventHandler line = (s,e) => {
                        if (e.Data == null) return;
                        lock (recent) {
                            recent.AppendLine(e.Data);
                            if (recent.Length > 16000) recent.Remove(0, recent.Length - 16000);
                        }
                        if (e.Data.StartsWith("[progress] ")) {
                            int percent;
                            if (Int32.TryParse(e.Data.Substring(11).Trim(), out percent))
                                Dispatcher.BeginInvoke(new Action(delegate {
                                    if (!busy || !prepare) return;
                                    progress.Value = Math.Max(0, Math.Min(100, percent));
                                    caption.Text = "Preparando… " + percent + "%";
                                }));
                        }
                        if (e.Data.StartsWith("[window] presenting") || e.Data.StartsWith("Conferindo SHA-256") || e.Data.StartsWith("[setup] ")) {
                            bool opened = e.Data.StartsWith("[window]");
                            Dispatcher.BeginInvoke(new Action(delegate {
                                if (!busy) return;
                                caption.Text = opened ? "Em jogo" : e.Data.StartsWith("[setup] ") ? e.Data.Substring(8) : "Conferindo ISO…";
                                if (opened) WindowState = WindowState.Minimized;
                            }));
                        }
                    };
                    process.ErrorDataReceived += line;
                    process.OutputDataReceived += line;
                    process.Start();
                    process.BeginErrorReadLine();
                    process.BeginOutputReadLine();
                    await Task.Run(() => process.WaitForExit());
                    if (process.ExitCode != 0) {
                        string log = recent.ToString();
                        if (log.Contains("Integridade do ambiente inválida")) needsRepair = true;
                        else if (log.Contains("Hash da ISO") || log.Contains("Imagem incompat") || log.Contains("ISO SLUS_216.64"))
                            problem = "Escolha a ISO original da edição USA/Canada (SLUS_216.64) em “Localizar a ISO”.";
                        else if (log.Contains("Conflito de compila")) problem = "O jogo está sendo compilado ou a pasta está bloqueada. Aguarde o fim da compilação.";
                        else if (log.Contains("O ELF")) problem = "O executável extraído não corresponde à ISO. Execute Compilar.cmd novamente.";
                        else if (log.Contains("do idioma") || log.Contains("invalid language pack") || log.Contains("preparar o idioma"))
                            problem = "Não foi possível preparar os textos. Confira a pasta idiomas do projeto ou selecione Inglês para jogar com os textos originais.";
                        else if (prepare) problem = "Não foi possível preparar o jogo. Verifique a conexão e o espaço em disco e tente novamente.\n\n" + log.Substring(Math.Max(0, log.Length - 240));
                        else problem = "O jogo foi interrompido. Tente a resolução nativa (1×). Confira o último registro na pasta saves\\SLUS-21664\\logs da instalação.";
                    }
                    selectedIso = null;
                }
            } catch (Exception ex) {
                problem = "Não foi possível iniciar o jogo. " + ex.Message;
            } finally {
                progress.Visibility = Visibility.Collapsed;
                Busy(false);
                WindowState = WindowState.Normal;
                Activate();
                RefreshDisc();
            }
            if (needsRepair) Dialog("Ambiente alterado",
                "Os arquivos da compilação não correspondem à verificação anterior. Uma nova preparação preservará o ambiente antigo em quarentena e pode exigir downloads.",
                "Preparar novamente", async delegate { await Play(true); });
            else if (problem != null) Dialog("Não foi possível jogar", problem);
            else if (prepare) Dialog("Jogo preparado", "A compilação terminou. Mantenha a ISO conectada para jogar.", "Jogar", async delegate { await Play(); });
        }

        [STAThread]
        public static int Main(string[] args) {
            try {
                bool first;
                using (var mutex = new Mutex(true, @"Local\CastawaySLUS21664Launcher", out first)) {
                    if (!first) {
                        MessageBox.Show("O launcher já está aberto. Use Alt + Tab para voltar à janela.", "Castaway Recomp");
                        return 0;
                    }
                    var app = new Application();
                    var launcher = new Launcher();
#if LAUNCHER_TEST
                    return launcher.RunTests(app, args);
#else
                    return app.Run(launcher);
#endif
                }
            } catch (Exception ex) {
#if LAUNCHER_TEST
                File.WriteAllText(Path.Combine(Path.GetDirectoryName(args[0]), "test-error.txt"), ex.ToString());
#else
                MessageBox.Show("Não foi possível abrir o launcher.\n" + ex.GetBaseException().Message, "Castaway Recomp");
#endif
                return 1;
            }
        }
    }
}
