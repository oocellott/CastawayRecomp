using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Threading;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Markup;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Diagnostics;
using Microsoft.Win32;
using Forms = System.Windows.Forms;

[assembly: AssemblyTitle("Instalar Castaway Recomp")]

namespace Castaway {
    sealed class Setup : Window {
        static readonly Assembly Self = Assembly.GetExecutingAssembly();
        static readonly Version Build = Self.GetName().Version;
        static readonly string[] Files = Self.GetManifestResourceNames().Where(n => n.StartsWith("payload/"))
            .Select(n => n.Substring(8)).ToArray();
        string root;
        readonly string menu, desktop, sibling;
        string app { get { return Path.Combine(root, "app"); } }
        const string RegistryPath = @"Software\CastawayRecomp";
        readonly Grid view;
        bool done;

        T Find<T>(string name) where T : FrameworkElement { return (T)view.FindName(name); }
        Button Button(string name) { return Find<Button>(name); }
        CheckBox Option(string name) { return Find<CheckBox>(name); }
        string Launcher { get { return Path.Combine(app, "Castaway.exe"); } }
        string Link(string folder) { return Path.Combine(folder,"Castaway Recomp.lnk"); }
        string Marker(string folder) { return Path.Combine(folder,"installed.txt"); }

        Setup(string target, string programs, string desk) {
            root = target;
            menu = programs;
            desktop = desk;
            sibling = Path.GetFullPath(Path.Combine(AppDomain.CurrentDomain.BaseDirectory, @"..\work"));
            bool installed = File.Exists(Marker(app));
            Title = "Castaway Recomp";
            WindowStartupLocation = WindowStartupLocation.CenterScreen;
            ResizeMode = ResizeMode.NoResize;
            SizeToContent = SizeToContent.WidthAndHeight;
            using (var stream = Self.GetManifestResourceStream("Setup.xaml")) view = (Grid)XamlReader.Load(stream);
            Content = view;
            using (var stream = Self.GetManifestResourceStream("Ilha.png")) {
                var bitmap = new BitmapImage();
                bitmap.BeginInit();
                bitmap.CacheOption = BitmapCacheOption.OnLoad;
                bitmap.StreamSource = stream;
                bitmap.EndInit();
                Find<Image>("Island").Source = bitmap;
            }
            Find<TextBlock>("Version").Text = "INSTALAÇÃO     /     v" + Build.ToString(3);
            Find<TextBlock>("Title").Text = installed ? "Atualizar ou reparar o launcher" : "Instalar para este usuário";
            Find<TextBlock>("Info").Text = installed ? "O instalador preserva seus saves, a compilação local e as preferências." :
                "O jogo não está incluído. Use sua ISO USA/Canada de PS2. A primeira compilação precisa de internet e pode levar vários minutos.";
            Find<TextBox>("Dest").Text = root;
            Find<TextBox>("Dest").IsReadOnly = installed;
            Button("Browse").IsEnabled = !installed;
            Button("Browse").Click += delegate {
                using (var picker = new Forms.FolderBrowserDialog()) {
                    picker.Description = "Escolha a pasta do Castaway Recomp";
                    picker.ShowNewFolderButton = true;
                    if (Directory.Exists(Find<TextBox>("Dest").Text)) picker.SelectedPath = Find<TextBox>("Dest").Text;
                    if (picker.ShowDialog() == Forms.DialogResult.OK) Find<TextBox>("Dest").Text = picker.SelectedPath;
                }
            };
            if (installed) {
                Option("Desktop").IsChecked = File.Exists(Link(desktop));
                Button("Remove").Visibility = Visibility.Visible;
            } else if (!File.Exists(Path.Combine(root,"work.txt")) && !Directory.Exists(Path.Combine(root,"local"))
                && File.Exists(Path.Combine(sibling,"castaway.local.json"))
                && File.Exists(Path.Combine(sibling,@"ps2-native-recomp-main\build\native-castaway\ps2run.exe"))) {
                Option("Reuse").Visibility = Visibility.Visible;
                Option("Reuse").ToolTip = sibling;
                Option("Reuse").IsChecked = true;
            }
            Button("Next").Content = installed ? "Atualizar" : "Instalar";
            Button("Next").Click += delegate {
                if (!done) Change(false);
                else {
                    try { Process.Start(new ProcessStartInfo(Launcher) { WorkingDirectory = app }); Close(); }
                    catch (Exception ex) { MessageBox.Show(this, ex.Message, Title); }
                }
            };
            Button("Remove").Click += delegate {
                if (MessageBox.Show(this,"Remover o launcher e seus atalhos? Seus dados e a compilação local serão mantidos.",
                    Title, MessageBoxButton.YesNo, MessageBoxImage.Question, MessageBoxResult.No) == MessageBoxResult.Yes) Change(true);
            };
            Button("Cancel").Click += delegate { Close(); };
        }

        void Change(bool remove) {
            try {
                if (!remove) {
                    var chosen = Find<TextBox>("Dest").Text.Trim();
                    if (String.IsNullOrWhiteSpace(chosen) || chosen.Length < 3 ||
                        !Char.IsLetter(chosen[0]) || chosen[1] != ':' || chosen[2] != Path.DirectorySeparatorChar)
                        throw new IOException("Informe uma pasta local com caminho completo.");
                    chosen = Path.GetFullPath(chosen).TrimEnd(Path.DirectorySeparatorChar);
                    if (String.Equals(chosen, Path.GetPathRoot(chosen).TrimEnd(Path.DirectorySeparatorChar), StringComparison.OrdinalIgnoreCase))
                        throw new IOException("Escolha uma pasta dentro do disco, por exemplo D:\\CastawayRecomp.");
                    if (!String.Equals(chosen, root.TrimEnd(Path.DirectorySeparatorChar), StringComparison.OrdinalIgnoreCase)
                        && File.Exists(Marker(Path.Combine(chosen, "app"))))
                        throw new IOException("Já existe uma instalação nessa pasta. Abra o instalador para essa instalação.");
                    root = chosen;
                }
                bool first;
                using (var guard = new Mutex(true, @"Local\CastawaySLUS21664Launcher", out first)) {
                    if (!first) throw new IOException("Feche o launcher e o jogo antes de continuar.");
                    Apply(remove);
                }
                done = true;
                Find<TextBox>("Dest").IsReadOnly = true;
                Button("Browse").IsEnabled = false;
                Option("Desktop").Visibility = Option("Reuse").Visibility = Button("Remove").Visibility = Visibility.Collapsed;
                Find<TextBlock>("Title").Text = remove ? "Launcher removido" : "Tudo pronto para jogar";
                Find<TextBlock>("Info").Text = remove ? "Os dados locais foram preservados." :
                    "Abra o Castaway Recomp pelo menu Iniciar. Para procurar novas versões, clique em Buscar atualizações no launcher.";
                Button("Next").Content = "Abrir launcher";
                if (remove) Button("Next").Visibility = Visibility.Collapsed;
                Button("Cancel").Content = "Fechar";
            } catch (Exception ex) {
#if SETUP_TEST
                throw new IOException(ex.Message, ex);
#else
                MessageBox.Show(this,ex.Message,Title,MessageBoxButton.OK,MessageBoxImage.Warning);
#endif
            }
        }

        void Shortcut(string folder, bool wanted) {
            Directory.CreateDirectory(folder);
            var link = Link(folder);
            dynamic shell = Activator.CreateInstance(Type.GetTypeFromProgID("WScript.Shell"));
            dynamic shortcut = shell.CreateShortcut(link);
            if (File.Exists(link) && !String.Equals(shortcut.TargetPath, Launcher, StringComparison.OrdinalIgnoreCase))
                return;
            if (!wanted) { if (File.Exists(link)) File.Delete(link); return; }
            shortcut.TargetPath = Launcher;
            shortcut.WorkingDirectory = app;
            shortcut.IconLocation = Launcher + ",0";
            shortcut.Save();
        }

        static void Clean(string dir) {
            // Remove apenas os arquivos conhecidos do pacote. Conserva qualquer outro conteúdo.
            foreach (var name in Files) File.Delete(Path.Combine(dir,name));
            File.Delete(Path.Combine(dir,"installed.txt"));
            foreach (var name in new[] {"config","scripts","idiomas",""}) {
                var path = Path.Combine(dir,name);
                if (Directory.Exists(path) && !Directory.EnumerateFileSystemEntries(path).Any()) Directory.Delete(path);
            }
        }

        void Apply(bool remove) {
            Directory.CreateDirectory(root);
            bool old = File.Exists(Marker(app));
            if (Directory.Exists(app) && !old) throw new IOException("Há uma pasta app desconhecida no destino. Os arquivos foram preservados.");
            if (!remove && old && File.Exists(Launcher) && AssemblyName.GetAssemblyName(Launcher).Version > Build)
                throw new IOException("Já existe uma versão mais nova instalada.");
            var stage = Path.Combine(root, "new-" + Guid.NewGuid().ToString("N"));
            var backup = Path.Combine(root, "old-" + Guid.NewGuid().ToString("N"));
            if (!remove) {
                foreach (var name in Files) {
                    var path = Path.Combine(stage,name);
                    Directory.CreateDirectory(Path.GetDirectoryName(path));
                    using (var data = Self.GetManifestResourceStream("payload/" + name))
                    using (var output = File.Open(path,FileMode.CreateNew)) data.CopyTo(output);
                }
                if (AssemblyName.GetAssemblyName(Path.Combine(stage,"Castaway.exe")).Version != Build)
                    throw new InvalidDataException("O launcher e o instalador têm versões diferentes.");
                File.WriteAllText(Marker(stage),Build.ToString(3));
            }
            bool moved = false, added = false, linked = false;
            bool hadMenu = File.Exists(Link(menu)), hadDesktop = File.Exists(Link(desktop));
            var reference = Path.Combine(root, "work.txt");
            try {
                if (old) { Directory.Move(app,backup); moved = true; }
                if (!remove) {
                    Directory.Move(stage,app);
                    added = true;
                    if (Option("Reuse").IsChecked == true && !File.Exists(reference)) {
                        File.WriteAllText(reference,sibling);
                        linked = true;
                    }
                }
                Shortcut(menu,!remove);
                Shortcut(desktop,!remove && Option("Desktop").IsChecked == true);
#if !SETUP_TEST
                if (!remove) {
                    using (var key = Registry.CurrentUser.CreateSubKey(RegistryPath)) key.SetValue("InstallRoot", root);
                }
#endif
            } catch {
                if (added) Directory.Move(app,stage);
                if (moved) Directory.Move(backup,app);
                if (linked) File.Delete(reference);
                Shortcut(menu,hadMenu);
                Shortcut(desktop,hadDesktop);
                throw;
            }
            if (moved) {
                try { Clean(backup); } catch (IOException) { /* A versão ativa já foi trocada. */ }
            }
        }

        [STAThread]
        static int Main(string[] args) {
            try {
#if SETUP_TEST
                var dir = Path.Combine(Path.GetFullPath(args[0]),"check-"+Guid.NewGuid().ToString("N"));
                Directory.CreateDirectory(dir);
                var setup = new Setup(dir, Path.Combine(dir,"start"), Path.Combine(dir,"desk"));
                setup.view.Measure(new Size(596,530));
                setup.view.Arrange(new Rect(0,0,596,530));
                setup.view.UpdateLayout();
                var screen = new RenderTargetBitmap(596,530,96,96,PixelFormats.Pbgra32);
                screen.Render(setup.view);
                var png = new PngBitmapEncoder();
                png.Frames.Add(BitmapFrame.Create(screen));
                using (var file = File.Create(Path.Combine(dir,"setup.png"))) png.Save(file);
                var custom = Path.Combine(dir, "Disco alternativo", "Castaway Recomp");
                setup.Find<TextBox>("Dest").Text = custom;
                setup.Change(false);
                if (!String.Equals(setup.root,custom,StringComparison.OrdinalIgnoreCase) || !File.Exists(setup.Launcher))
                    throw new Exception("Destino personalizado");
                if (!File.Exists(setup.Launcher) || !File.Exists(setup.Link(setup.menu)) || !File.Exists(setup.Link(setup.desktop))) throw new Exception("Atalhos");
                var data = Directory.CreateDirectory(Path.Combine(dir,"local","saves")).FullName;
                var flag = Path.Combine(data,"test.txt");
                File.WriteAllText(flag,"teste");
                setup.Apply(false);
                if (File.ReadAllText(flag)!="teste") throw new Exception("Atualização");
                setup.Apply(true);
                if (File.Exists(setup.Launcher) || File.Exists(setup.Link(setup.menu)) || File.Exists(setup.Link(setup.desktop)) || File.ReadAllText(flag)!="teste") throw new Exception("Remoção");
                setup.Apply(false);
                File.WriteAllText(Path.Combine(dir,"ok.txt"), String.Join("\n",Files));
                return 0;
#else
                var root = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),@"Programs\CastawayRecomp");
                using (var key = Registry.CurrentUser.OpenSubKey(RegistryPath)) {
                    var saved = key == null ? null : key.GetValue("InstallRoot") as string;
                    if (!String.IsNullOrWhiteSpace(saved) && Path.IsPathRooted(saved)) root = saved;
                }
                var setup = new Setup(root, Environment.GetFolderPath(Environment.SpecialFolder.Programs),
                    Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory));
                return new Application().Run(setup);
#endif
            } catch (Exception ex) {
#if SETUP_TEST
                File.WriteAllText(Path.Combine(args[0],"erro.txt"), ex.ToString());
#else
                MessageBox.Show(ex.Message,"Castaway Recomp");
#endif
                return 1;
            }
        }
    }
}
