"""Verifica a alteração segura do script usando o ZIP fixado como argumento."""
import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("runtime", root / "scripts/runtime.py")
runtime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runtime)
archive = Path(sys.argv.pop(1))


class PortSecurity(unittest.TestCase):
    def test_pinned_patch(self):
        with zipfile.ZipFile(archive) as source:
            name = next(n for n in source.namelist() if n.endswith("/scripts/port.sh"))
            original = source.read(name)
        patched = runtime.secure_port(original)
        self.assertNotEqual(original, patched)
        self.assertEqual(runtime.secure_port(patched), patched)
        self.assertNotIn(b'ln "$image" "$iso"', patched)
        with self.assertRaises(RuntimeError):
            runtime.secure_port(patched + b"\n# alteracao\n")

    def test_prepare_is_idempotent(self):
        with tempfile.TemporaryDirectory() as folder, zipfile.ZipFile(archive) as source:
            root = Path(folder)
            for relative in ("scripts/port.sh", "runtime/src/disc.cpp",
                             "runtime/src/gs/gpu/gpu.cpp", "runtime/src/system.cpp"):
                name = next(n for n in source.namelist() if n.endswith("/" + relative))
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(source.read(name))
            runtime.prepare(root)
            first = (root / "scripts/port.sh").read_bytes()
            runtime.prepare(root)
            self.assertEqual((root / "scripts/port.sh").read_bytes(), first)


if __name__ == "__main__":
    unittest.main()
