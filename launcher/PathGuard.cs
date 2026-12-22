using System;
using System.Collections.Generic;
using System.IO;
using System.Security.Cryptography;
using System.Text;
using System.Security.AccessControl;
using System.Security.Principal;

namespace Castaway {
    public static class PathGuard {
        static readonly SecurityIdentifier User = WindowsIdentity.GetCurrent().User;
        static readonly string[] Trusted = {
            User.Value, "S-1-5-18", "S-1-5-32-544",
            "S-1-5-80-956008885-3418522649-1831038044-1853292631-2271478464"
        };
        const FileSystemRights Control = FileSystemRights.Delete | FileSystemRights.DeleteSubdirectoriesAndFiles |
            FileSystemRights.ChangePermissions | FileSystemRights.TakeOwnership;
        const FileSystemRights Modify = Control | FileSystemRights.Write;

        static bool TrustedId(IdentityReference id) {
            return Array.IndexOf(Trusted, id.Translate(typeof(SecurityIdentifier)).Value) >= 0;
        }

        static void CheckAcl(FileSystemSecurity acl, string path, FileSystemRights forbidden) {
            if (!TrustedId(acl.GetOwner(typeof(SecurityIdentifier))))
                throw new IOException("Proprietário não confiável em " + path);
            foreach (FileSystemAccessRule rule in acl.GetAccessRules(true, true, typeof(SecurityIdentifier))) {
                if (rule.AccessControlType != AccessControlType.Allow ||
                    (rule.PropagationFlags & PropagationFlags.InheritOnly) != 0) continue;
                // OWNER RIGHTS se refere ao proprietário já verificado acima.
                if (rule.IdentityReference.Value == "S-1-3-4") continue;
                if ((rule.FileSystemRights & forbidden) != 0 && !TrustedId(rule.IdentityReference))
                    throw new IOException("Outros usuários podem alterar " + path + ". Escolha uma pasta privada.");
            }
        }

        static string Full(string path) {
            string full = Path.GetFullPath(path);
            if (full.Length < 3 || !Char.IsLetter(full[0]) || full[1] != ':' || full[2] != '\\')
                throw new IOException("Use uma pasta local com permissões do Windows.");
            return full;
        }

        static void CheckEntry(string path, bool directory, FileSystemRights forbidden) {
            var attributes = File.GetAttributes(path);
            if ((attributes & FileAttributes.ReparsePoint) != 0)
                throw new IOException("Redirecionamento de arquivos recusado em " + path);
            if (directory != ((attributes & FileAttributes.Directory) != 0))
                throw new IOException("Tipo de caminho inesperado em " + path);
            var acl = directory ? (FileSystemSecurity)Directory.GetAccessControl(path) : File.GetAccessControl(path);
            CheckAcl(acl, path, forbidden);
        }

        // Confere os ancestrais antes de criar ou abrir qualquer descendente.
        static void WalkDirectory(string path, bool create) {
            string full = Full(path);
            var chain = new Stack<string>();
            for (var p = new DirectoryInfo(full); p != null; p = p.Parent) chain.Push(p.FullName);
            while (chain.Count > 0) {
                string current = chain.Pop();
                if (!Directory.Exists(current)) {
                    if (!create) throw new DirectoryNotFoundException(current);
                    var acl = new DirectorySecurity();
                    acl.SetAccessRuleProtection(true, false);
                    foreach (var sid in new[] { User, new SecurityIdentifier("S-1-5-18"), new SecurityIdentifier("S-1-5-32-544") })
                        acl.AddAccessRule(new FileSystemAccessRule(sid, FileSystemRights.FullControl,
                            InheritanceFlags.ContainerInherit | InheritanceFlags.ObjectInherit,
                            PropagationFlags.None, AccessControlType.Allow));
                    Directory.CreateDirectory(current, acl);
                }
                // A raiz de um volume não pode ser renomeada ou excluída.
                // Ainda recusamos permissões para excluir filhos ou alterar sua ACL.
                bool volumeRoot = String.Equals(current, Path.GetPathRoot(full), StringComparison.OrdinalIgnoreCase);
                var forbidden = chain.Count == 0 ? Modify :
                    (volumeRoot ? Control & ~FileSystemRights.Delete : Control);
                CheckEntry(current, true, forbidden);
            }
        }

        public static void EnsureDirectory(string path) { WalkDirectory(path, true); }
        public static void CheckDirectory(string path) { WalkDirectory(path, false); }

        public static void CheckFile(string path) {
            CheckDirectory(Path.GetDirectoryName(Full(path)));
            CheckEntry(path, false, Modify);
        }

        public static void CheckTree(string path) {
            CheckDirectory(path);
            var pending = new Stack<string>();
            pending.Push(Full(path));
            while (pending.Count > 0) {
                string dir = pending.Pop();
                foreach (string entry in Directory.EnumerateFileSystemEntries(dir)) {
                    var attributes = File.GetAttributes(entry);
                    bool isDir = (attributes & FileAttributes.Directory) != 0;
                    CheckEntry(entry, isDir, Modify);
                    if (isDir) pending.Push(entry);
                }
            }
        }

        // O ambiente compilado é validado separadamente antes de cada uso.
        public static void CheckWorkspace(string path) {
            CheckDirectory(path);
            foreach (string entry in Directory.EnumerateFileSystemEntries(path)) {
                bool directory = (File.GetAttributes(entry) & FileAttributes.Directory) != 0;
                CheckEntry(entry, directory, Modify);
                string name = Path.GetFileName(entry);
                if (directory && (name.Equals("ps2-native-recomp-main", StringComparison.OrdinalIgnoreCase) ||
                    name.StartsWith("quarantine-", StringComparison.OrdinalIgnoreCase))) continue;
                if (directory) CheckTree(entry);
            }
        }

        // A impressão cobre código, ferramentas e entradas de compilação reutilizadas.
        static readonly HashSet<string> CodeExtensions = new HashSet<string>(StringComparer.OrdinalIgnoreCase) {
            "", ".exe", ".dll", ".pyd", ".pyc", ".pyo", ".pth", ".pyz", ".whl", ".so", ".com", ".ps1", ".psm1", ".psd1", ".py", ".pyw", ".sh",
            ".cmd", ".bat", ".vbs", ".vbe", ".wsf", ".hta", ".scr", ".cpl", ".ocx", ".js", ".mjs", ".cjs",
            ".pl", ".awk", ".lua", ".zip", ".cmake", ".ninja", ".cs", ".csproj", ".sln", ".vcxproj", ".rs", ".ps1xml",
            ".c", ".cc", ".cpp", ".cxx", ".h", ".hpp", ".inc", ".s", ".asm", ".o", ".obj", ".a", ".lib",
            ".bc", ".ll", ".td", ".ld", ".syms", ".json", ".xml", ".ini", ".cfg", ".toml", ".yaml", ".yml", ".props", ".targets", ".rsp", ".def", ".rc", ".txt", ".manifest"
        };

        public static string Fingerprint(string path) { return Fingerprint(path, false, false); }
        static string Fingerprint(string path, bool skipLive, bool allFiles) {
            CheckTree(path);
            string root = Full(path).TrimEnd(Path.DirectorySeparatorChar) + Path.DirectorySeparatorChar;
            var files = new List<string>();
            foreach (string file in Directory.EnumerateFiles(root, "*", SearchOption.AllDirectories)) {
                if (skipLive && IsLivePath(file.Substring(root.Length))) continue;
                if (allFiles || CodeExtensions.Contains(Path.GetExtension(file)))
                    files.Add(file);
            }
            files.Sort(StringComparer.OrdinalIgnoreCase);
            using (var combined = SHA256.Create())
            using (var single = SHA256.Create()) {
                foreach (string file in files) {
                    byte[] name = Encoding.UTF8.GetBytes(file.Substring(root.Length).Replace('\\', '/').ToLowerInvariant() + "\0");
                    combined.TransformBlock(name, 0, name.Length, name, 0);
                    byte[] digest;
                    using (var input = File.OpenRead(file)) digest = single.ComputeHash(input);
                    combined.TransformBlock(digest, 0, digest.Length, digest, 0);
                }
                combined.TransformFinalBlock(new byte[0], 0, 0);
                return BitConverter.ToString(combined.Hash).Replace("-", "");
            }
        }

        static bool IsLivePath(string relative) {
            string p = relative.Replace('/', '\\');
            const string prefix = @"games\castaway\";
            if (p.StartsWith(prefix, StringComparison.OrdinalIgnoreCase)) p = p.Substring(prefix.Length);
            return p.Equals("entries.txt", StringComparison.OrdinalIgnoreCase)
                || p.StartsWith(@"vu1-live\", StringComparison.OrdinalIgnoreCase)
                || p.StartsWith(@"ee-live\", StringComparison.OrdinalIgnoreCase)
                || p.StartsWith(@"overlays\", StringComparison.OrdinalIgnoreCase);
        }

        public static string EngineFingerprint(string engine) { return Fingerprint(engine, true, false); }

        public static string LiveFingerprint(string engine) {
            string game = Path.Combine(engine, @"games\castaway");
            CheckTree(game);
            var parts = new List<string>();
            foreach (string name in new[] { "vu1-live", "ee-live", "overlays" }) {
                string dir = Path.Combine(game, name);
                parts.Add(name + ":" + (Directory.Exists(dir) ? Fingerprint(dir, false, true) : "-"));
            }
            string entries = Path.Combine(game, "entries.txt");
            if (File.Exists(entries)) {
                using (var sha = SHA256.Create())
                using (var input = File.OpenRead(entries))
                    parts.Add("entries:" + BitConverter.ToString(sha.ComputeHash(input)).Replace("-", ""));
            } else parts.Add("entries:-");
            using (var sha = SHA256.Create())
                return BitConverter.ToString(sha.ComputeHash(Encoding.UTF8.GetBytes(String.Join("|", parts)))).Replace("-", "");
        }

        public static string RuntimeFingerprint(string engine) {
            var parts = new List<string>();
            foreach (string relative in new[] { @"build\native-castaway", @"tools\portable\python", @"tools\portable\llvm-mingw", "scripts", @"games\castaway" }) {
                string dir = Path.Combine(engine, relative);
                if (!Directory.Exists(dir)) throw new DirectoryNotFoundException(dir);
                parts.Add(relative == @"games\castaway" ? Fingerprint(dir, true, false) : Fingerprint(dir));
            }
            using (var sha = SHA256.Create())
                return BitConverter.ToString(sha.ComputeHash(Encoding.UTF8.GetBytes(String.Join("|", parts)))).Replace("-", "");
        }
    }
}
