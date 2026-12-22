"""Verifica aplicação, migração e integridade do ajuste de HUD."""
import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

PROJECT = Path(__file__).resolve().parents[1]
UPSTREAM = Path(sys.argv.pop(1)).resolve() if len(sys.argv) > 1 else None
spec = importlib.util.spec_from_file_location("runtime", PROJECT / "scripts/runtime.py")
runtime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runtime)


@unittest.skipUnless(UPSTREAM, "Informe a pasta da revisão original do runtime.")
class HudTests(unittest.TestCase):
    def test_patch_migration_and_integrity(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ["scripts/port.sh"] + ["runtime/src/" + n for n in runtime.CHANGES]:
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(UPSTREAM / name, target)
            system = root / "runtime/src/system.cpp"
            old = system.read_bytes().replace(
                b"bool widescreen_wanted() {",
                b"bool widescreen_active() { return g_options.widescreen; }\n\nbool widescreen_wanted() {",
            )
            system.write_bytes(old)
            runtime.prepare(root)
            gs = root / "runtime/src/gs/gs.cpp"
            result = gs.read_bytes()
            shader = root / "runtime/src/gs/gpu/gs.wgsl"
            shader_result = shader.read_bytes()
            self.assertIn(b"castaway_hud_kind", result)
            self.assertIn(b"ui_adaptive", shader_result)
            self.assertIn(b"depth_ui >= 0xFE00u", shader_result)
            self.assertIn(b"SCALE > 1u && flat_ui", shader_result)
            self.assertIn(b"px = f32(x);", shader_result)
            self.assertIn(b"py = f32(y);", shader_result)
            self.assertIn(b"smoothstep(0.0, 1.5, ex)", shader_result)
            self.assertIn(b"smoothstep(0.0, 1.5, ey)", shader_result)
            self.assertIn(b"g_castaway_wide.load", system.read_bytes())
            runtime.prepare(root)
            self.assertEqual(result, gs.read_bytes())
            self.assertEqual(shader_result, shader.read_bytes())
            gs.write_bytes(result + b"\n// alterado\n")
            with self.assertRaises(RuntimeError):
                runtime.prepare(root)
            self.assertTrue(gs.read_bytes().endswith(b"// alterado\n"))


if __name__ == "__main__":
    unittest.main()
