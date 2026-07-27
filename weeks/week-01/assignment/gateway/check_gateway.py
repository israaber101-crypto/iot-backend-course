#!/usr/bin/env python3
"""Self-check for the Week 01 IoT Gateway project.

Run it against your iot-gateway repository. It inspects the project the way a
person would: structure, environment hygiene, dependencies, the endpoints
themselves, and your Git history.

    python check_gateway.py --repo ~/code/iot-gateway
    python check_gateway.py --repo . 7          # one assignment
    python check_gateway.py --repo . --full     # also rebuild a clean venv (slow)

To test the endpoints it imports your app in a subprocess, preferring your
project's own .venv. Nothing is modified and nothing is uploaded.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import sysconfig
import tempfile
from pathlib import Path

PASS, FAIL, MANUAL, SKIP = "PASS", "FAIL", "  ~ ", "  - "
SYMBOL = {PASS: "PASS", FAIL: "FAIL", MANUAL: "  ~ ", SKIP: "  - "}

COMMIT_RE = re.compile(r"^w\d{2}: .+")
IMPORT_RE = re.compile(r"^\s*(?:import|from)\s+([A-Za-z_][A-Za-z0-9_]*)", re.M)
REQ_NAME_RE = re.compile(r"^\s*([A-Za-z0-9._-]+)")

# import name -> distribution name, where they differ in ways students hit
IMPORT_TO_DIST = {"dotenv": "python-dotenv", "yaml": "pyyaml", "PIL": "pillow"}


class Result:
    def __init__(self, status: str, message: str, hint: str = ""):
        self.status, self.message, self.hint = status, message, hint


def ok(m: str) -> Result:
    return Result(PASS, m)


def no(m: str, hint: str = "") -> Result:
    return Result(FAIL, m, hint)


def manual(m: str) -> Result:
    return Result(MANUAL, m)


def skip(m: str, hint: str = "") -> Result:
    return Result(SKIP, m, hint)


class Project:
    """Everything the checks need to know about the student's repository."""

    def __init__(self, root: Path, full: bool = False):
        self.root = root
        self.full = full
        self._probe: dict | None = None

    # --- files ---------------------------------------------------------------

    def read(self, relative: str) -> str | None:
        path = self.root / relative
        try:
            return path.read_text(encoding="utf-8", errors="ignore")
        except (OSError, IsADirectoryError):
            return None

    def exists(self, relative: str) -> bool:
        return (self.root / relative).exists()

    def python_files(self) -> list[Path]:
        return [
            p
            for p in self.root.rglob("*.py")
            if ".venv" not in p.parts and "venv" not in p.parts
        ]

    # --- git -----------------------------------------------------------------

    def git(self, *args: str) -> str:
        proc = subprocess.run(
            ["git", *args], cwd=self.root, capture_output=True, text=True
        )
        return proc.stdout.strip() if proc.returncode == 0 else ""

    def commits(self) -> list[str]:
        out = self.git("log", "--format=%s")
        return [line for line in out.splitlines() if line]

    def tracked(self) -> set[str]:
        out = self.git("ls-files")
        return {line for line in out.splitlines() if line}

    # --- dependencies --------------------------------------------------------

    def requirements(self) -> set[str]:
        text = self.read("requirements.txt") or ""
        names = set()
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            match = REQ_NAME_RE.match(line)
            if match:
                names.add(normalise(match.group(1)))
        return names

    def third_party_imports(self) -> set[str]:
        stdlib = set(getattr(sys, "stdlib_module_names", ()))
        found = set()
        for path in self.python_files():
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for name in IMPORT_RE.findall(text):
                if name in stdlib or name in {"app", "experiments"}:
                    continue
                found.add(normalise(IMPORT_TO_DIST.get(name, name)))
        return found

    # --- running the app -----------------------------------------------------

    def interpreter(self) -> Path:
        """The student's own venv python if there is one, else ours."""
        for candidate in (
            self.root / ".venv" / "bin" / "python",
            self.root / ".venv" / "Scripts" / "python.exe",
            self.root / "venv" / "bin" / "python",
        ):
            if candidate.exists():
                return candidate
        return Path(sys.executable)

    def endpoints_unavailable(self) -> Result | None:
        """A clear message when the checker itself cannot reach the app."""
        probe = self.probe()
        if probe.get("missing_dep") == "httpx":
            return skip(
                "cannot test your endpoints — the checker needs httpx",
                "Your app is probably fine. Install the checker's dependency: "
                "pip install httpx",
            )
        if not probe.get("booted"):
            return no(
                f"your app did not start: {probe.get('error', 'unknown error')}",
                "Fix this first — every endpoint check depends on it. "
                "Try: uvicorn app.main:app --reload",
            )
        return None

    def probe(self) -> dict:
        """Import the app and exercise its endpoints, in a subprocess."""
        if self._probe is not None:
            return self._probe
        script = PROBE_SCRIPT.replace("__REPO__", json.dumps(str(self.root)))
        proc = subprocess.run(
            [str(self.interpreter()), "-c", script],
            capture_output=True,
            text=True,
            timeout=120,
        )
        marker = "@@RESULT@@"
        for line in proc.stdout.splitlines():
            if line.startswith(marker):
                self._probe = json.loads(line[len(marker):])
                return self._probe
        detail = (proc.stderr or proc.stdout).strip().splitlines()
        self._probe = {
            "booted": False,
            "error": detail[-1] if detail else "no output from the app",
        }
        return self._probe


def normalise(name: str) -> str:
    return name.lower().replace("_", "-")


PROBE_SCRIPT = r"""
import json, sys, traceback
sys.path.insert(0, __REPO__)
out = {"booted": False}
try:
    try:
        from fastapi.testclient import TestClient
    except Exception:
        # TestClient needs httpx, which is not required to run the app itself.
        print("@@RESULT@@" + json.dumps({"booted": False, "missing_dep": "httpx"}))
        raise SystemExit(0)
    from app.main import app
    client = TestClient(app)
    out["booted"] = True
    out["routes"] = sorted(
        {(getattr(r, "path", "") or "") for r in app.routes}
    )
    def call(method, path, **kw):
        try:
            r = client.request(method, path, **kw)
            try:
                body = r.json()
            except Exception:
                body = None
            return {"status": r.status_code, "body": body,
                    "headers": {k.lower(): v for k, v in r.headers.items()}}
        except Exception as exc:
            return {"error": str(exc)}
    out["root"] = call("GET", "/")
    out["health"] = call("GET", "/health")
    out["missing"] = call("GET", "/definitely-not-a-real-path")
    out["wrong_verb"] = call("POST", "/")
    valid = {"device_id": "ESP32-01", "temperature": 27.4}
    out["reading_valid"] = call("POST", "/sensor-reading", json=valid)
    out["reading_bad_type"] = call(
        "POST", "/sensor-reading",
        json={"device_id": "ESP32-01", "temperature": "very hot"})
    out["reading_missing"] = call(
        "POST", "/sensor-reading", json={"device_id": "ESP32-01"})
    out["openapi"] = call("GET", "/openapi.json")
except Exception:
    out["error"] = traceback.format_exc().strip().splitlines()[-1]
print("@@RESULT@@" + json.dumps(out))
"""


# --- assignment checks -------------------------------------------------------


def check_01(p: Project) -> Result:
    missing = [f for f in ("README.md", "requirements.txt", ".gitignore") if not p.exists(f)]
    if not p.exists("app/main.py"):
        missing.append("app/main.py")
    if missing:
        return no(f"missing: {', '.join(missing)}")
    tracked = p.tracked()
    committed_venv = sorted({t.split("/")[0] for t in tracked if t.startswith((".venv/", "venv/"))})
    if committed_venv:
        return no(
            f"the virtualenv is committed ({committed_venv[0]}/)",
            "Add it to .gitignore, then: git rm -r --cached .venv",
        )
    reqs = p.requirements()
    lacking = [d for d in ("fastapi", "uvicorn") if d not in reqs]
    if lacking:
        return no(
            f"requirements.txt does not list: {', '.join(lacking)}",
            "pip install fastapi uvicorn && pip freeze > requirements.txt",
        )
    commits = p.commits()
    if len(commits) < 3:
        return no(f"{len(commits)} commit(s), assignment 1 asks for at least 3")
    readme = p.read("README.md") or ""
    if readme.count(".") < 2:
        return no("README.md says almost nothing", "Two sentences minimum: what it is, how to run it.")
    return ok(f"structure, .gitignore, {len(reqs)} pinned deps, {len(commits)} commits")


def check_02(p: Project) -> Result:
    doc = p.read("docs/environment.md")
    if doc is None:
        return no("docs/environment.md not found")
    topics = {
        "python version": ("--version", "version"),
        "interpreter path": ("which", "where", "get-command", "path"),
        "installed packages": ("pip list", "pip freeze"),
        "pip location": ("pip --version", "site-packages", "pip -V"),
    }
    lower = doc.lower()
    missing = [name for name, keys in topics.items() if not any(k in lower for k in keys)]
    if missing:
        return no(f"does not cover: {', '.join(missing)}")
    if len(doc.split()) < 120:
        return no(
            "the report is very short",
            "Each answer needs a sentence in your own words, not just output.",
        )
    return ok(f"environment report covers all four areas ({len(doc.split())} words)")


def check_03(p: Project) -> Result:
    have = [f for f in ("experiments/echo_server.py", "experiments/echo_client.py") if p.exists(f)]
    if len(have) < 2:
        return no("need both experiments/echo_server.py and experiments/echo_client.py")
    server = p.read("experiments/echo_server.py") or ""
    if "socket" not in server:
        return no("echo_server.py does not use the socket module")
    notes = p.read("docs/tcp-notes.md")
    if notes is None:
        return no("docs/tcp-notes.md not found", "Three questions at the end of assignment 3.")
    if len(notes.split()) < 60:
        return no("tcp-notes.md is too thin to have answered three questions")
    return ok("socket server, client, and reflection notes present")


def check_04(p: Project) -> Result:
    blocked = p.endpoints_unavailable()
    if blocked:
        return blocked
    probe = p.probe()
    root = probe.get("root", {})
    if root.get("status") != 200:
        return no(f"GET / returned {root.get('status')}, expected 200")
    if root.get("body") != {"status": "ok"}:
        return no(f'GET / returned {root.get("body")!r}, expected {{"status": "ok"}}')
    health = probe.get("health", {})
    if health.get("status") != 200:
        return no(f"GET /health returned {health.get('status')}, expected 200")
    if not isinstance(health.get("body"), dict):
        return no("GET /health did not return a JSON object")
    return ok("GET / and GET /health both answer correctly")


def check_05(p: Project) -> Result:
    doc = p.read("docs/http-notes.md")
    if doc is None:
        return no("docs/http-notes.md not found")
    lower = doc.lower()
    needed = {"404": "404", "405": "405", "allow header": "allow", "content-type": "content-type"}
    missing = [name for name, key in needed.items() if key not in lower]
    if missing:
        return no(f"does not discuss: {', '.join(missing)}")
    probe = p.probe()
    if probe.get("booted"):
        missing_code = probe.get("missing", {}).get("status")
        verb_code = probe.get("wrong_verb", {}).get("status")
        if missing_code != 404 or verb_code != 405:
            return no(
                f"your app answers {missing_code} for an unknown path and "
                f"{verb_code} for a wrong verb; expected 404 and 405"
            )
    return ok("HTTP investigation documented, and your app really does return 404/405")


def check_06(p: Project) -> Result:
    doc = p.read("docs/api-design.md")
    if doc is None:
        return no("docs/api-design.md not found")
    lower = doc.lower()
    verbs = [v for v in ("get", "post", "put", "delete") if v in lower]
    if len(verbs) < 4:
        return no(f"only mentions {', '.join(verbs).upper() or 'no verbs'}; the table needs all four")
    if "|" not in doc:
        return no("no table found", "The deliverable is a table plus five answers.")
    if len(doc.split()) < 150:
        return no("too short to contain the five justifications")
    return ok("design document with all four verbs and written justification")


def check_07(p: Project) -> Result:
    blocked = p.endpoints_unavailable()
    if blocked:
        return blocked
    probe = p.probe()
    valid = probe.get("reading_valid", {})
    if valid.get("status") == 404:
        return no("POST /sensor-reading does not exist yet")
    if valid.get("status") != 201:
        return no(
            f"a valid reading returned {valid.get('status')}, expected 201",
            'Use @app.post("/sensor-reading", status_code=201).',
        )
    for label, key in (("a non-numeric temperature", "reading_bad_type"),
                       ("a missing field", "reading_missing")):
        code = probe.get(key, {}).get("status")
        if code != 422:
            return no(
                f"{label} returned {code}, expected 422",
                "Take a Pydantic model as the parameter and FastAPI does this for you.",
            )
    source = p.read("app/main.py") or ""
    if "BaseModel" not in source:
        return no(
            "no Pydantic model in app/main.py",
            "The validation must come from a model, not from hand-written checks.",
        )
    return ok("POST /sensor-reading: 201 when valid, 422 when not, model-driven")


def check_08(p: Project) -> Result:
    blocked = p.endpoints_unavailable()
    if blocked:
        return blocked
    probe = p.probe()
    body = probe.get("health", {}).get("body")
    if not isinstance(body, dict):
        return no("GET /health did not return a JSON object")
    expected = {
        "cpu_percent": (int, float),
        "ram_used_mb": int,
        "ram_total_mb": int,
        "uptime_seconds": int,
        "python_version": str,
    }
    missing = [f for f in expected if f not in body]
    if missing:
        return no(
            f"/health is missing {', '.join(missing)}",
            "Still stubbed? Assignment 8 replaces the placeholders with real values.",
        )
    wrong = [
        f"{f}={body[f]!r}" for f, kind in expected.items() if not isinstance(body[f], kind)
    ]
    if wrong:
        return no(f"wrong types: {', '.join(wrong)}", "MB as int, not bytes or a string.")
    if body["ram_total_mb"] > 4_000_000:
        return no(
            f"ram_total_mb is {body['ram_total_mb']} — that looks like bytes, not megabytes"
        )
    if body["ram_used_mb"] > body["ram_total_mb"]:
        return no("ram_used_mb is greater than ram_total_mb")
    if body["uptime_seconds"] > 86_400:
        return no(
            f"uptime_seconds is {body['uptime_seconds']} — that is host uptime, "
            "not how long your process has been running"
        )
    source = p.read("app/main.py") or ""
    if "response_model" not in source:
        return no("no response_model= on /health", "Declare what you promise to send.")
    if "psutil" not in p.requirements():
        return no("psutil is missing from requirements.txt", "pip freeze > requirements.txt")
    return ok("real CPU/RAM/uptime, correctly typed, declared with response_model")


def check_09(p: Project) -> Result:
    doc = p.read("docs/protocols.md")
    if doc is None:
        return no("docs/protocols.md not found")
    lower = doc.lower()
    systems = {
        "weather station": ("weather",),
        "video surveillance": ("video", "surveillance", "camera"),
        "chat": ("chat",),
        "thermostat": ("thermostat",),
    }
    missing = [n for n, keys in systems.items() if not any(k in lower for k in keys)]
    if missing:
        return no(f"does not cover: {', '.join(missing)}")
    protocols = [x for x in ("rest", "mqtt", "coap", "http", "websocket") if x in lower]
    if len(protocols) < 2:
        return no(
            "no comparison between protocols",
            "Each choice has to be argued against at least one alternative.",
        )
    if len(doc.split()) < 200:
        return no("too short for four justifications of 3-5 sentences")
    return ok(f"all four systems argued, {len(doc.split())} words")


def check_10(p: Project) -> Result:
    reqs = p.requirements()
    if not reqs:
        return no("requirements.txt is empty or missing")
    imported = p.third_party_imports()
    unpinned = sorted(imported - reqs)
    if unpinned:
        return no(
            f"imported but not in requirements.txt: {', '.join(unpinned)}",
            "A clean machine would fail here. pip freeze > requirements.txt",
        )
    readme = (p.read("README.md") or "").lower()
    steps = {
        "venv creation": ("venv",),
        "activation": ("activate",),
        "install": ("pip install",),
        "run": ("uvicorn",),
    }
    missing = [n for n, keys in steps.items() if not any(k in readme for k in keys)]
    if missing:
        return no(f"README does not document: {', '.join(missing)}")
    if "scripts\\activate" not in readme and "scripts/activate" not in readme:
        return no(
            "README gives no Windows activation command",
            "A third of your class cannot follow these instructions.",
        )
    if not p.full:
        return ok(f"all {len(imported)} imports pinned, README documents setup (use --full to rebuild a venv)")
    return rebuild_from_requirements(p)


def rebuild_from_requirements(p: Project) -> Result:
    """--full: build a throwaway venv from requirements.txt and import the app."""
    with tempfile.TemporaryDirectory() as tmp:
        venv_dir = Path(tmp) / "venv"
        made = subprocess.run(
            [sys.executable, "-m", "venv", str(venv_dir)], capture_output=True, text=True
        )
        if made.returncode != 0:
            return skip("could not create a temporary virtualenv")
        binary = "Scripts" if sysconfig.get_platform().startswith("win") else "bin"
        python = venv_dir / binary / ("python.exe" if binary == "Scripts" else "python")
        install = subprocess.run(
            [str(python), "-m", "pip", "install", "-q", "-r", str(p.root / "requirements.txt")],
            capture_output=True, text=True, timeout=600,
        )
        if install.returncode != 0:
            tail = (install.stderr or "").strip().splitlines()
            return no(
                "a clean environment could not install your requirements.txt",
                tail[-1] if tail else "",
            )
        script = PROBE_SCRIPT.replace("__REPO__", json.dumps(str(p.root)))
        run = subprocess.run([str(python), "-c", script], capture_output=True, text=True, timeout=120)
        if "@@RESULT@@" not in run.stdout:
            tail = (run.stderr or "").strip().splitlines()
            return no(
                "your app does not run in a clean environment built from requirements.txt",
                tail[-1] if tail else "",
            )
        return ok("a clean environment built from requirements.txt runs your app")


def check_final(p: Project) -> Result:
    commits = p.commits()
    meaningful = [c for c in commits if COMMIT_RE.match(c)]
    if len(meaningful) < 4:
        return no(
            f"{len(meaningful)} commit(s) in 'w01: ...' form, the rubric wants at least 4"
        )
    return manual(
        f"{len(meaningful)} meaningful commits; PR quality and written work are marked by a human"
    )


CHECKS = {
    1: ("Create your backend project", check_01),
    2: ("Know your environment", check_02),
    3: ("Speak TCP by hand", check_03),
    4: ("Your first API", check_04),
    5: ("Explore HTTP", check_05),
    6: ("Design the sensor API", check_06),
    7: ("Receive a sensor reading", check_07),
    8: ("Make /health real", check_08),
    9: ("Choose the right protocol", check_09),
    10: ("Make it reproducible", check_10),
    11: ("Final challenge", check_final),
}


def hygiene(p: Project) -> list[str]:
    warnings = []
    tracked = p.tracked()
    secrets = [t for t in tracked if t == ".env" or t.endswith("/.env")]
    if secrets:
        warnings.append(f"secret file committed: {', '.join(secrets)}")
    venv = sorted({t.split('/')[0] for t in tracked if t.startswith(('.venv/', 'venv/'))})
    if venv:
        warnings.append(f"virtualenv committed: {venv[0]}/")
    caches = [t for t in tracked if "__pycache__" in t]
    if caches:
        warnings.append(f"{len(caches)} __pycache__ file(s) committed")
    return warnings


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("only", nargs="*", type=int, help="assignment numbers (1-11)")
    parser.add_argument("--repo", default=".", help="path to your iot-gateway repository")
    parser.add_argument(
        "--full", action="store_true",
        help="also rebuild a clean venv from requirements.txt (slow, needs network)",
    )
    args = parser.parse_args(argv)

    root = Path(args.repo).expanduser().resolve()
    if not root.is_dir():
        print(f"{root} is not a directory.")
        return 2

    project = Project(root, full=args.full)
    wanted = args.only or sorted(CHECKS)
    unknown = [n for n in wanted if n not in CHECKS]
    if unknown:
        print(f"No such assignment: {unknown[0]}. Pick from 1-11.")
        return 2

    print(f"\nIoT Gateway — checking {root}\n")
    passed = failed = 0
    for number in wanted:
        title, check = CHECKS[number]
        try:
            result = check(project)
        except Exception as exc:  # a broken project must not crash the checker
            result = no(f"check could not run: {exc}")
        label = "Final" if number == 11 else f"{number:>2}."
        print(f"  [{SYMBOL[result.status]}] {label} {title}")
        print(f"        {result.message}")
        if result.hint:
            print(f"        → {result.hint}")
        if result.status == PASS:
            passed += 1
        elif result.status == FAIL:
            failed += 1

    warnings = hygiene(project)
    if warnings:
        print("\n  Repository hygiene:")
        for w in warnings:
            print(f"        ! {w}")

    print(f"\n  {passed} passed, {failed} to fix.")
    if not project.exists(".git"):
        print("\n  Note: this folder is not a Git repository, so history cannot be checked.")
    print()
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
