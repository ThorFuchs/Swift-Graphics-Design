# Vendored font source candidates

Unmodified upstream font binaries and their exact notices live under `Vendor/Fonts/<category>/<source-id>/`. This tree is **not** a SwiftPM target resource, a font installation, or a runtime/default-selector admission. Each category wave has its own immutable-source lock under `Design/FontVendor-*.lock.json`; the historical `Design/FontSources.lock.json` remains evidence of the earlier R0 inventory.

## Wave policy

1. Import only the reviewed design shortlist for the primary category; keep optional comparators separate.
2. Pin source commit/release and artifact identity; preserve upstream filenames, copyright/license, upstream metadata and additional notices. No automatic font modification, subsetting, renaming or family substitution.
3. Verify bytes offline, including exact sizes, SHA-256 and Git blob identities where available. Record OpenType metadata, licensing and script/style gaps. `fsType` is an embedding flag, not a substitute for the actual license.
4. Review specimens on a common optical baseline, then test on the supported native and portable renderers. Test coverage and fallbacks explicitly; partial script coverage does not automatically disqualify an intentionally specialized family.
5. Record a per-family KEEP / REPLACE / HOLD decision; only a separate resource-admission change may update the shipped bundle, runtime bindings, defaults, or fallback policies.

For imported OFL fonts, the adjacent original `OFL.txt` governs the font files, which are not relicensed under the repository's software license. Retain the notices whenever shipping copies. Large CJK/color-emoji payloads need a separate storage and delivery decision before import; do not silently substitute system fonts or commit LFS pointers as if they were payload bytes.

## Waves

- [FV-W01 — sans](../../Design/FontVendor-W01-sans.md): source custody complete; visual/native QA and runtime admission not complete.
