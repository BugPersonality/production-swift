"""Check the installed skill graph separately from repository documentation."""
import json
import re
from pathlib import Path
from urllib.parse import unquote

import yaml

root = Path(__file__).resolve().parents[1]
skills = root / "skills"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def load(path):
    return json.loads((root / path).read_text())


plugin = load("plugin.json")
claude = load(".claude-plugin/plugin.json")
for key in ("name", "version", "description", "author", "license", "keywords"):
    require(plugin[key] == claude[key], f"Metadata drift: {key}")
name = plugin["name"]
require(name == "production-swift" and re.fullmatch(r"\d+\.\d+\.\d+", plugin["version"]), "Plugin identity")
require(plugin["license"] == "MIT OR Apache-2.0", "License mismatch")
label = plugin["extensions"]["com.openai"]["interface"]["displayName"]
for path, source in [(".claude-plugin/marketplace.json", "./"),
                     (".agents/plugins/marketplace.json", {"source": "local", "path": "./"})]:
    market = load(path)
    entry, = market["plugins"]
    require(market["name"] == entry["name"] == name and entry["source"] == source, path)
    if path.startswith(".agents"):
        require(market["interface"]["displayName"] == label, path)
    else:
        require(entry["description"] == plugin["description"], path)

entries = set(skills.glob("*/SKILL.md"))
require(entries, "No skills")
for folder in skills.iterdir():
    if folder.is_dir():
        require(folder / "SKILL.md" in entries, f"Missing entry: {folder}")
for path in entries:
    prefix, front, body = path.read_text().split("---\n", 2)
    data = yaml.safe_load(front)
    key = path.parent.name
    require(not prefix and body.strip() and re.fullmatch(r"swift-[a-z0-9]+(?:-[a-z0-9]+)*", key), key)
    require(data["name"] == key and len(key) <= 64 and data["license"] == plugin["license"], key)
    require(0 < len(data["description"].strip()) <= 1024, key)

docs = {p for p in root.rglob("*.md") if not {".build", ".git"}.intersection(p.parts)}
edges = {}
for path in docs:
    body = path.read_text()
    require(len(re.findall(r"^```", body, re.M)) % 2 == 0, f"Unclosed fence: {path}")
    edges[path] = set()
    for url in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)", body):
        if url.startswith("https://"):
            continue
        file, _, anchor = url.partition("#")
        target = (path.parent / unquote(file)).resolve() if file else path
        scope = skills if path.is_relative_to(skills) else root
        require(target.is_relative_to(scope) and target.exists(), f"{path}: broken link {url}")
        if anchor:
            titles = re.findall(r"^#+ (.+)$", target.read_text(), re.M)
            ids = {re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-") for t in titles}
            require(anchor in ids, f"{path}: broken anchor {url}")
        edges[path].add(target)

seen = set()
pending = list(entries)
while pending:
    path = pending.pop()
    if path not in seen:
        seen.add(path)
        pending.extend(edges.get(path, ()))
missing = {path for path in docs if path.is_relative_to(skills)} - seen
require(not missing, f"Unreachable references: {missing}")
require(entries == edges.get(root / "README.md", set()) & entries, "README catalog drift")
print(f"{len(entries)} skills, {len(seen - entries)} references, local links and four manifests OK")
