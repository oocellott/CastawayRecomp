"""Verifica alterações locais usando uma cópia mínima da revisão fixada."""
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

PROJECT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
if UPSTREAM:
    sys.argv.pop(1)


def module(name):
    spec = importlib.util.spec_from_file_location(name, PROJECT / "scripts" / (name + ".py"))
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


@unittest.skipUnless(UPSTREAM, "Informe a pasta da revisão original do runtime.")
class InterfaceTests(unittest.TestCase):
    def test_patch_and_integrity(self):
        interface = module("interface")
        manifest = json.loads((PROJECT / "scripts/interface-edits.json").read_text("utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in manifest:
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(UPSTREAM / name, target)
            interface.prepare(root)
            result = {name: (root / name).read_bytes() for name in manifest}
            for name, data in result.items():
                self.assertEqual(interface.digest(data), manifest[name]["final"])
            interface.prepare(root)
            self.assertEqual(result, {name: (root / name).read_bytes() for name in manifest})
            first = next(iter(manifest))
            last = next(reversed(manifest))
            shutil.copyfile(UPSTREAM / first, root / first)
            (root / last).write_bytes(b"alterado")
            with self.assertRaises(RuntimeError):
                interface.prepare(root)
            self.assertEqual((root / first).read_bytes(), (UPSTREAM / first).read_bytes())

    def test_port_idempotent(self):
        runtime = module("runtime")
        original = (UPSTREAM / "scripts/port.sh").read_bytes()
        patched = runtime.secure_port(original)
        self.assertEqual(runtime.secure_port(patched), patched)
        self.assertIn(b"00433B00 3C013FE3", patched)
        self.assertIn(b"00433B04 34218E2A", patched)
        with self.assertRaises(RuntimeError):
            runtime.secure_port(original + b"\n# alteracao")


if __name__ == "__main__":
    unittest.main()
