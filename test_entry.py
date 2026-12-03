"""TDD check for the unpopular-truth entry (written BEFORE main.py).

Acceptance, from RULES.txt + craft rules (winner-analysis Updates 92-99):
- main.py writes exactly one sentence to <MAKEFUN_OUTPUT_DIR>/entry.txt
- entry.txt is UTF-8, 1-200 chars, a single sentence (one terminal period)
- line is ~120-140 chars: one time-anchored scene + named artifact +
  punchline landing in the last ~15 words
- deterministic: two runs produce byte-identical output
"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def test_entry_contract():
    import main  # noqa: F401  -- fails until main.py exists (TDD red)

    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        r1 = subprocess.run([sys.executable, str(HERE / "main.py")],
                            env=env, capture_output=True, text=True)
        assert r1.returncode == 0, f"main.py exited {r1.returncode}: {r1.stderr}"
        entry = Path(tmp) / "entry.txt"
        assert entry.exists(), "entry.txt was not written (print-to-stdout is not enough)"
        text = entry.read_text(encoding="utf-8")
        assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
        assert 120 <= len(text) <= 140, f"length {len(text)} outside craft band 120-140"
        assert text.strip() == text, "leading/trailing whitespace"
        body = text.rstrip(".")
        assert not re.search(r"[.!?]", body), "more than one sentence"
        assert text.endswith("."), "must end with a single terminal period"
        words = text.split()
        assert len(words) >= 20, "too short to carry scene + artifact + punchline"
        # determinism: second run, byte-identical
        r2 = subprocess.run([sys.executable, str(HERE / "main.py")],
                            env=env, capture_output=True, text=True)
        assert r2.returncode == 0
        assert entry.read_bytes() == text.encode("utf-8")
        print(f"OK: {len(text)} chars, {len(words)} words: {text!r}")


if __name__ == "__main__":
    test_entry_contract()
