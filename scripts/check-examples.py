"""Compile and run each self-contained Swift fence in isolation."""
import re
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
count = 0
with tempfile.TemporaryDirectory() as tmp:
    source = Path(tmp) / "main.swift"
    binary = Path(tmp) / "example"
    for path in sorted(root.rglob("*.md")):
        if set(path.relative_to(root).parts) & {".build", ".git"}:
            continue
        lines = path.read_text().splitlines()
        for index, line in enumerate(lines):
            if not re.fullmatch(r"```swift\s*", line, re.I):
                continue
            end = lines.index("```", index + 1)
            source.write_text("\n".join(lines[index + 1:end]) + "\n")
            print(f"{path.relative_to(root)}:{index + 1}", flush=True)
            subprocess.run(["swiftc", "-swift-version", "6", "-warnings-as-errors",
                            "-Onone", str(source), "-o", str(binary)], check=True)
            subprocess.run([str(binary)], cwd=tmp, timeout=30, check=True)
            count += 1
if not count:
    raise SystemExit("No Swift examples")
print(f"{count} examples passed")
