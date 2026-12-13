"""Require working positive controls and the intended diagnostic on each bad input."""
import platform
import subprocess
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]


def probe(args, code, diagnostic=None, *, warning=False):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "Probe.swift"
        path.write_text(code + "\n")
        result = subprocess.run([*args, str(path)], text=True, capture_output=True)
        output = result.stdout + result.stderr
        print(" ".join(map(str, args)), diagnostic or "positive control", result.returncode)
        if bool(result.returncode) != bool(diagnostic and not warning):
            raise SystemExit(output or "Unexpected exit status")
        if diagnostic and diagnostic not in output:
            raise SystemExit("Wrong diagnostic\n" + output)


lint = ["swift", "format", "lint", "--strict", "--configuration", root / "lints/.swift-format"]
probe(lint, "func read(_ input: Int?) -> Int { input ?? 0 }")
probe(lint, "func read(_ input: Int?) -> Int { input! }", "NeverForceUnwrap")
probe(lint, "func read(_ load: () throws -> Int) -> Int { try! load() }", "NeverUseForceTry")

check = ["swiftc", "-typecheck", "-strict-concurrency=complete", "-swift-version"]
capture = """final class Box { var text = "" }
func publish(_ box: Box) -> @Sendable () -> String {
  { box.text }
}"""
probe(check + ["6"], "func publish(_ text: String) -> @Sendable () -> String { { text } }")
probe(check + ["5"], capture, "non-sendable type", warning=True)
probe(check + ["6"], capture, "non-sendable type")
probe(check + ["6"], "func keys() -> some Sequence<Int> { [] as [Int] }")
probe(check + ["6"], "func keys() -> some Sequence<Int> { fatalError() }", "conform to 'Sequence'")

# A default argument can preserve a call but break a function reference.
direct = 'let pinned = Channel(title: "Reading")'
reference = "let make: (String) -> Channel = Channel.init(title:)"
original = "struct Channel { init(title: String) {} }"
changed = "struct Channel { init(title: String, subtitle: String? = nil) {} }"
probe(check + ["6"], "\n".join([original, direct, reference]))
probe(check + ["6"], "\n".join([changed, direct]))
probe(check + ["6"], "\n".join([changed, direct, reference]), "init(title:)")

if platform.system() == "Darwin":
    call = """import Foundation
func read(_ request: URLRequest) async throws -> Data {
  try await URLSession.shared.data(for: request, delegate: nil).0
}"""
    triple = platform.machine() + "-apple-macosx"
    probe(check + ["6", "-target", triple + "12.0"], call)
    probe(check + ["6", "-target", triple + "11.0"], call, "only available in macOS 12")
else:
    print("Apple SDK availability probes pending")
