using System.Reflection;

[assembly: AssemblyVersion("0.1.4.0")]
[assembly: AssemblyFileVersion("0.1.4.0")]

namespace Castaway {
    internal static class ProjectVersions {
        // Tags já publicadas antes da mudança de numeração permanecem reservadas.
        internal static bool IsLegacy(System.Version version) {
            return version != null && version.Major == 1 && version.Revision <= 0 &&
                ((version.Minor == 1 && version.Build == 0) ||
                 (version.Minor == 2 && version.Build >= 0 && version.Build <= 2));
        }
    }
}
