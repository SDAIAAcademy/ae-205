"""When does a change of configuration reach the service? (lab 2.2, check yourself)

    uv run python tools/settings_binding.py

It plays three moments with the insurer's own settings module: the service starts and builds its Settings,
then an operator changes CLAIMS_LOOKUP_MS and the key file, then something reads the configuration
again. It prints what each reader sees. Files go to runs/binding/ and are deleted at the end.
"""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from claims_service import settings  # noqa: E402

RUNS = Path("runs") / "binding"


def show(label: str, s: settings.Settings) -> None:
    print(f"  {label:<44} lookup_ms={s.lookup_ms:<6} lookup_key={s.lookup_key or '(none)'}")


def main() -> int:
    RUNS.mkdir(parents=True, exist_ok=True)
    key_file = RUNS / "lookup.key"
    saved = {k: os.environ.get(k) for k in ("CLAIMS_LOOKUP_MS", "CLAIMS_LOOKUP_KEY", "CLAIMS_LOOKUP_KEY_FILE")}
    try:
        os.environ.pop("CLAIMS_LOOKUP_KEY", None)
        os.environ["CLAIMS_LOOKUP_KEY_FILE"] = str(key_file)
        os.environ["CLAIMS_LOOKUP_MS"] = "120"
        key_file.write_text("key-version-1\n", encoding="utf-8")

        print("1. The service starts: create_app() builds its Settings once")
        at_start = settings.load()
        show("Settings held by the running service", at_start)

        print("2. An operator sets CLAIMS_LOOKUP_MS=300 and writes key-version-2 into the key file")
        os.environ["CLAIMS_LOOKUP_MS"] = "300"
        key_file.write_text("key-version-2\n", encoding="utf-8")

        print("3. Who sees the change?")
        show("the same Settings object, read again", at_start)
        show("settings.load() called again (a new process)", settings.load())
        print(f"  {'the key file itself, read on every call':<44} {key_file.read_text(encoding='utf-8').strip()}")
        return 0
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(RUNS, ignore_errors=True)
        if RUNS.parent.is_dir() and not any(RUNS.parent.iterdir()):
            RUNS.parent.rmdir()


if __name__ == "__main__":
    raise SystemExit(main())
