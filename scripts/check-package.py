"""Exercise the real SwiftPM runner, then challenge all three order relations."""
import shutil
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp) / "Lookup"
    shutil.copytree(root / "checks/Lookup", project, ignore=shutil.ignore_patterns(".build", ".swiftpm"))

    def run(*args, failure=None):
        result = subprocess.run(["swift", *args], cwd=project, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, timeout=240)
        print("swift", *args, flush=True)
        print(result.stdout, flush=True)
        if failure is None:
            result.check_returncode()
        elif not result.returncode or failure not in result.stdout:
            raise SystemExit(f"Expected test failure in {failure}")
        return result.stdout

    run("build", "--target", "Lookup", "-Xswiftc", "-warnings-as-errors")
    def inventory():
        return sorted(line.strip() for line in run("test", "list").splitlines()
                      if line.strip().startswith(("LookupTests.", "LookupTests/")))

    before = inventory()
    names = "\n".join(before)
    over = "testOverLimit" if "testOverLimit" in names else "overLimit"
    for case in ("belowLimit", "exactLimit", over):
        if case not in names:
            raise SystemExit("Missing discovery: " + case)

    def verify():
        output = run("test")
        for marker in ("belowLimit() passed", "exactLimit() passed",
                       "testOverLimit" if over == "testOverLimit" else "overLimit() passed"):
            if marker not in output:
                raise SystemExit("Missing execution: " + marker)
        if over == "testOverLimit" and not any(
            over in line and "passed" in line for line in output.splitlines()
        ):
            raise SystemExit("XCTest case didn't pass")

    verify()
    source = project / "Sources/Lookup/Limit.swift"
    original = source.read_text()
    if original.count("count <= limit") != 1:
        raise SystemExit("Mutation site changed")
    for replacement, case in [("count < limit", "exactLimit"), ("count >= limit", over),
                              ("count == limit", "belowLimit"),
                              ("count >= 0 && count <= limit", "belowLimit")]:
        print(f"Mutation: count <= limit becomes {replacement}", flush=True)
        source.write_text(original.replace("count <= limit", replacement))
        output = run("test", failure=case)
        if not any(case in line and ("failed" in line or "issue" in line) for line in output.splitlines()):
            raise SystemExit("No case-specific failure")
    source.write_text(original)
    verify()
    if inventory() != before:
        raise SystemExit("Test inventory changed")
