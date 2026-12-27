"""Checks the library and the examples from clean sources. Can be run from any directory."""
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
MODULES = ("Nexialismus/Bounds.lean", "Examples.lean", "Check.lean")
THEOREMS = ("belowTarget", "belowWithReserve", "shipment", "inspection")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def verify():
    pin = (ROOT / "lean-toolchain").read_text().strip().split(":v")[-1]
    try:
        version = subprocess.check_output(["lean", "--version"], cwd=ROOT, text=True)
    except (OSError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Lean {pin} is required. {exc}") from exc
    require(f"version {pin}," in version, f"Lean {pin} is required. Got {version}")
    print(version.strip())

    with tempfile.TemporaryDirectory() as tmp:
        build = Path(tmp)

        def run(source, output=None):
            args = ["lean", "-DwarningAsError=true"]
            if output:
                output.parent.mkdir(parents=True, exist_ok=True)
                args.extend(["-o", str(output)])
            return subprocess.run([*args, source], cwd=ROOT, env=dict(os.environ, LEAN_PATH=tmp),
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)

        for name in MODULES:
            result = run(name, (build / name).with_suffix(".olean"))
            require(result.returncode == 0, result.stdout)
        expected = [f"'Nexialismus.{th}' does not depend on any axioms" for th in THEOREMS]
        require(result.stdout.splitlines() == expected, "Check the dependencies.\n" + result.stdout)
        print(result.stdout.strip())

        # When the bound equals the target, a false strict premise must not be accepted.
        controls = [
            ("equality", "import Nexialismus.Bounds\n"
             "example : ¬ 10 ≤ 10 := Nexialismus.belowTarget (Nat.le_refl 10) (by decide)\n",
             "10 < 10"),
            ("gap", "example : False := by sorry\n", "declaration uses 'sorry'"),
        ]
        for label, code, error in controls:
            path = build / "Control.lean"
            path.write_text(code, encoding="utf-8")
            result = run(str(path))
            require(result.returncode != 0 and error in result.stdout,
                    f"Unexpected result ({label}).\n{result.stdout}")
            print(f"Control ({label}) rejected as expected.")
        print("Check passed")


if __name__ == "__main__":
    verify()
