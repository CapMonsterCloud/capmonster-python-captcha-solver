"""Gate for examples/: manifest is valid and every example compiles and imports.

Checks:
  1. examples/index.json is a valid JSON object and every value is an existing file.
  2. Every examples/**/*.py compiles.
  3. Every name imported from `capmonstercloudclient...` in an example exists in the SDK.
  4. Every example from the manifest runs to the "Solution:" line against a local mock of the CapMonster Cloud API
     (the requests are built and sent by the real SDK). Each example runs twice: as is, and with the commented
     own-proxy block uncommented. The mock validates every createTask body: client key, non-empty task type,
     no null/"None" values, a valid websiteUrl/websiteURL, proxy fields (and the proxy itself in the own-proxy run).
     The example must print a non-empty solution.

No real network calls are made and no API key is needed.
"""
import ast
import importlib
import json
import os
import pathlib
import py_compile
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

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

# 4. Run the examples against a mock API
created = []  # createTask bodies received during the current run
problems = []


def validate_request(body):
    found = []
    if not isinstance(body.get("clientKey"), str) or not body["clientKey"]:
        found.append("clientKey is missing")
    task = body.get("task")
    if not isinstance(task, dict):
        return found + ["task is missing"]
    if not isinstance(task.get("type"), str) or not task["type"]:
        found.append("task.type is missing")
    if len(task) < 2:
        found.append(f"task {task.get('type')} has no parameters")

    def walk(value, where):
        if value is None or value in ("None", "undefined", "[object Object]"):
            found.append(f"{where} = {value!r}")
        elif isinstance(value, list):
            for i, item in enumerate(value):
                walk(item, f"{where}[{i}]")
        elif isinstance(value, dict):
            for key, item in value.items():
                walk(item, f"{where}.{key}")

    walk(task, "task")
    for name in ("websiteURL", "websiteUrl"):
        if name in task:
            parsed = urlparse(str(task[name]))
            if parsed.scheme not in ("http", "https") or not parsed.netloc:
                found.append(f"{name} is not a valid http(s) URL: {task[name]!r}")
    if "proxyType" in task:
        for field in ("proxyAddress", "proxyPort"):
            if not task.get(field):
                found.append(f"proxyType is set but {field} is missing")
    return found


class MockApi(BaseHTTPRequestHandler):
    def do_POST(self):  # noqa: N802
        raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        route = self.path.split("?")[0]
        body = {"errorId": 0}
        if route == "/getBalance":
            body = {"errorId": 0, "balance": 1.23}
        elif route == "/createTask":
            parsed = json.loads(raw)
            created.append(parsed)
            problems.extend(validate_request(parsed))
            body = {"errorId": 0, "taskId": 1}
        elif route == "/getTaskResult":
            body = {"errorId": 0, "status": "ready", "cost": 0.001,
                    "solution": {"token": "mock-token", "gRecaptchaResponse": "mock-token"}}
        payload = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *args):
        pass


def run_example(path, uncomment, mock_url, tmp):
    rel = path.relative_to(ROOT)
    label = f"{rel}{' (own-proxy block uncommented)' if uncomment else ''}"
    source = path.read_text(encoding="utf-8")
    if any(ord(ch) > 0x400 and ord(ch) < 0x500 for ch in source):
        errors.append(f"{label}: contains Cyrillic text")
    if uncomment:
        lines = [line for line in source.splitlines() if line.strip() != '"""']
        if len(lines) == len(source.splitlines()):
            return  # no commented own-proxy block in this example
        source = "\n".join(lines) + "\n"
    target = pathlib.Path(tmp) / f"{path.stem}{'_proxy' if uncomment else ''}.py"
    target.write_text(source, encoding="utf-8")
    created.clear()
    problems.clear()
    env = {**os.environ, "CAPMONSTER_API_KEY": "test-key", "EXAMPLES_MOCK_URL": mock_url}
    try:
        done = subprocess.run([sys.executable, str(ROOT / ".github/scripts/examples_runner.py"), str(target)],
                              env=env, capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        errors.append(f"{label}: timed out")
        return
    output = done.stdout + done.stderr
    solution_lines = [line for line in done.stdout.splitlines() if line.startswith("Solution:")]
    if done.returncode != 0:
        errors.append(f"{label}: exit {done.returncode}\n{output[-800:]}")
    elif not created or created[0].get("clientKey") != "test-key":
        errors.append(f"{label}: key is not taken from CAPMONSTER_API_KEY")
    elif problems:
        errors.append(f"{label}: invalid createTask request: {'; '.join(problems)}")
    elif uncomment and "proxyType" not in created[0]["task"]:
        errors.append(f"{label}: own-proxy block is uncommented but the request has no proxy")
    elif not solution_lines or solution_lines[0].split(":", 1)[1].strip() in ("", "None", "{}", "[]"):
        errors.append(f"{label}: no solution was printed\n{output[-400:]}")


server = ThreadingHTTPServer(("127.0.0.1", 0), MockApi)
threading.Thread(target=server.serve_forever, daemon=True).start()
mock_url = f"http://127.0.0.1:{server.server_address[1]}"
runs = 0
with tempfile.TemporaryDirectory() as tmp:
    for rel in sorted({v for v in manifest.values() if isinstance(v, str)}):
        path = ROOT / rel
        if path.is_file():
            run_example(path, False, mock_url, tmp)
            run_example(path, True, mock_url, tmp)
            runs += 1
server.shutdown()

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(manifest)} manifest entries, {len(files)} example files compiled, {runs} examples run against the mock API")
