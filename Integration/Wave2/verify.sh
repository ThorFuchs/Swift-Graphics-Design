#!/usr/bin/env bash
# Fresh, isolated resolution of the Wave 2 label witness, with a record of what SwiftPM
# actually resolved and built. Usage: ./verify.sh   (WAVE2_RECORD=1 rewrites the evidence)
# Writes Evidence/results/<platform>/ (toolchain, resolution, checkouts, manifests,
# duplicate check, test log, artifact digests). Needs swift on PATH; on Linux
# pkg-config, libharfbuzz-dev and libfreetype-dev.
set -euo pipefail
cd "$(dirname "$0")"
platform="$(uname -s | tr '[:upper:]' '[:lower:]')-$(uname -m)"
out="Evidence/results/$platform"
scratch="$(mktemp -d)"
cache="$(mktemp -d)"
artifacts="$(mktemp -d)"
rm -rf "$out"; mkdir -p "$out"
trap 'rm -rf "$scratch" "$cache" "$artifacts"' EXIT
swift --version > "$out/toolchain.txt" 2>&1
rm -f Package.resolved
spm=(--scratch-path "$scratch" --cache-path "$cache" --disable-dependency-cache)
swift package "${spm[@]}" resolve > "$out/resolve.log" 2>&1
cp Package.resolved "$out/Package.resolved"
ls "$scratch/checkouts" | sort > "$out/checkouts.txt"
python3 - "$out" "$scratch" <<'PY'
import json, sys, os, collections, re
out, scratch = sys.argv[1], sys.argv[2]
pins = json.load(open(f"{out}/Package.resolved"))["pins"]
rows = sorted((p["identity"], p["state"].get("version") or "-", p["state"]["revision"]) for p in pins)
expected = {
    "swift-fonts": "8411d3c42b4a4a24a0cdb879efcce0281dc8e20c",
    "swift-typography": "d163a6e1fe806a431aaa76297139e87ee5729997",
    "swift-designtokens": "4954e2b57a21360fd45c06bb8536d7062b1539aa",
    "swift-typography-graphics": "9e182a50348f233681c84e623150de8c5fbaa98d",
    "swift-diagramkit": "31e3d56558094a4079643c2fd839eb918867f8e9",
    "swift-color": "ecd39842dc2a859a720fcafe2ed3c910b4c0d585",
}
by_id = {r[0]: r for r in rows}
problems = [f"{i} resolved {by_id.get(i)} instead of {r}" for i, r in expected.items()
            if by_id.get(i, (None, None, None))[2] != r]
names = collections.Counter(p["location"].rstrip("/").lower().removesuffix(".git").split("/")[-1] for p in pins)
problems += [f"package {n} appears {c} times" for n, c in names.items() if c > 1]
modules = collections.defaultdict(set)
manifests = [("Swift-Graphics-Design", "../../Package.swift")] + [
    (pkg, os.path.join(scratch, "checkouts", pkg, "Package.swift")) for pkg in sorted(os.listdir(f"{scratch}/checkouts"))]
with open(f"{out}/manifests.txt", "w") as f:
    for pkg, path in manifests:
        if not os.path.exists(path): continue
        text = open(path).read()
        tools = re.search(r"swift-tools-version:\s*([0-9.]+)", text)
        for m in re.finditer(r"\.(?:target|systemLibrary|binaryTarget|executableTarget)\(\s*name:\s*\"([^\"]+)\"", text):
            modules[m.group(1)].add(pkg)
        f.write(f"{pkg}: tools {tools.group(1) if tools else '?'}\n")
problems += [f"module {m} declared by {sorted(p)}" for m, p in modules.items() if len(p) > 1]
with open(f"{out}/resolution.md", "w") as f:
    f.write("| identity | version | revision |\n|---|---|---|\n")
    for r in rows: f.write(f"| {r[0]} | {r[1]} | `{r[2]}` |\n")
    f.write("\nProblems: " + ("none" if not problems else "; ".join(problems)) + "\n")
print(open(f"{out}/resolution.md").read())
if problems: sys.exit("FAIL: " + "; ".join(problems))
PY
swift build "${spm[@]}" --build-tests -j "${JOBS:-2}" > "$out/build.log" 2>&1
WAVE2_OUT="$artifacts" swift test "${spm[@]}" --skip-build > "$out/test.log" 2>&1
grep -E "Test run with" "$out/test.log" | tee "$out/summary.txt"
(cd "$artifacts" && find . -type f | sort | xargs sha256sum) > "$out/artifacts.sha256"
cat "$out/artifacts.sha256"
if [ -n "${WAVE2_ARTIFACTS:-}" ]; then mkdir -p "$WAVE2_ARTIFACTS" && cp -R "$artifacts/." "$WAVE2_ARTIFACTS/"; fi
