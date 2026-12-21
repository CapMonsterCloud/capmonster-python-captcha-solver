"""Gate for examples/: manifest is valid and every example compiles and imports.

Checks:
  1. examples/index.json is a valid JSON object and every value is an existing file.
  2. Every examples/**/*.py compiles.
  3. Every name imported from `capmonstercloudclient...` in an example exists in the SDK.

No network calls are made and no API key is needed.
"""
import ast
import importlib
import json
import pathlib
import py_compile
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
EXAMPLES = ROOT / "examples"
errors = []

# 1. Manifest
manifest_path = EXAMPLES / "index.json"
try:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
except Exception as exc:  # noqa: BLE001
    sys.exit(f"examples/index.json is not valid JSON: {exc}")
if not isinstance(manifest, dict):
    sys.exit("examples/index.json must be a flat JSON object")
for key, rel in manifest.items():
    if not isinstance(rel, str) or not (ROOT / rel).is_file():
        errors.append(f"manifest entry {key!r}: file {rel!r} does not exist")

# 2 + 3. Compile and import-check every example
files = sorted(EXAMPLES.rglob("*.py"))
for path in files:
    rel = path.relative_to(ROOT)
    try:
        py_compile.compile(str(path), doraise=True)
    except py_compile.PyCompileError as exc:
        errors.append(f"{rel}: does not compile: {exc.msg}")
        continue
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.level == 0 and (node.module or "").startswith("capmonstercloudclient"):
            try:
                module = importlib.import_module(node.module)
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{rel}: cannot import module {node.module}: {exc}")
                continue
            for alias in node.names:
                if not hasattr(module, alias.name):
                    errors.append(f"{rel}: {node.module} has no name {alias.name!r}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith("capmonstercloudclient"):
                    try:
                        importlib.import_module(alias.name)
                    except Exception as exc:  # noqa: BLE001
                        errors.append(f"{rel}: cannot import {alias.name}: {exc}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(manifest)} manifest entries, {len(files)} example files checked")
