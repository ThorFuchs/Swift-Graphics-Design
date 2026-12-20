// SPDX-License-Identifier: Apache-2.0
// CT-X01 label witness (issue #27): one real axis label from document role to the
// face whose outlines are drawn, on the shared candidate graph. Public API only.
import DesignTokens
import DiagramKit
import Fonts
import Foundation
import GraphicsDesign
import Testing
import Typography
import TypographyGraphics

let sourceSansRegular = "08df266400933d3178d081a45f94a08814c3e55b4b7dd2e0ff69cb1329f13ab6"
let sourceSansItalic = "430b9f0eb1170be0981706d14b6cf87122efba9d86c373bbdf69daf276421462"
let projectionCommit = "49a17f4f2601bcc36b8e88850b3eb9649c833251"

let labelText = "Jan 2027"
let labelRole = TokenPath("component.axisLabel.typography")
let artifactName = "axis-label-jan-2027"

let evidenceDirectory = URL(fileURLWithPath: #filePath).deletingLastPathComponent()
    .deletingLastPathComponent().deletingLastPathComponent().appendingPathComponent("Evidence")

func candidateLabel(resolver: FaceResolver) throws -> ResolvedTypography {
    try DTCGResolver.typographyCandidate().resolve()
        .resolveTypography(labelRole, bindings: FontBindings.candidate(), resolver: resolver)
}

/// The same label at a direct 12 pt: same query, weight and slope, other unit.
func directPointRequest(_ label: ResolvedTypography) throws -> FaceRequest {
    try FaceRequest(label.request.query, weight: label.request.weight, slope: label.request.slope, size: 12, unit: .point)
}

/// The projection bundled with the pinned Swift-Fonts revision, as JSON to vary.
func bundledProjection() throws -> [String: Any] {
    let data = try Data(contentsOf: FontLibrary.directory.appendingPathComponent("catalog-projection.json"))
    return try #require(try JSONSerialization.jsonObject(with: data) as? [String: Any])
}

func resolver(projection: [String: Any], root: URL = FontLibrary.directory) throws -> FaceResolver {
    FaceResolver(catalog: try FontCatalog(projection: try JSONSerialization.data(withJSONObject: projection), root: root))
}

func outcome(_ body: () throws -> Any) -> String {
    do { return "resolved \(try body())" } catch { return "\(error)" }
}

@Suite struct LabelWitnessTests {
    /// document role → semantic token → typed binding → exact face → measurement →
    /// SVG glyph paths from that face, with a JSON trace of every step.
    @Test func axisLabelThroughTheCandidateGraph() throws {
        let resolver = try FaceResolver.bundled()
        #expect(resolver.projection == FontProjectionIdentity(catalogRevision: "R1-VENDOR-R0", catalogCommit: projectionCommit))
        let label = try candidateLabel(resolver: resolver)
        #expect(label.style.fontFamily == "Source Sans 3", "display label, kept as written and never parsed")
        #expect(label.binding.query == .selector("sans.source") && label.binding.slope == .upright)
        #expect(label.face.familyID == "source-sans-3" && label.face.canonicalSelector == "sans.source")
        #expect(label.face.faceID == "source-sans-3/regular" && label.face.sha256 == sourceSansRegular && label.face.faceIndex == 0)

        var entries: [LabelTrace.Entry] = []
        var rendered: [RenderedLabel] = []
        for request in [label.request, try directPointRequest(label)] {
            let face = try resolver.resolve(request)
            let measured = try resolver.measure(labelText, script: .latin, with: request)
            let render = try LabelRenderer.render(labelText, resolved: face, resolver: resolver)
            // The requested, selected and drawn identities are one face.
            #expect(face.sha256 == label.face.sha256 && face.faceIndex == label.face.faceIndex)
            #expect(measured.face.sha256 == face.sha256 && measured.face.faceIndex == face.faceIndex)
            #expect(render.drawnSHA256 == face.sha256 && render.drawnFaceIndex == Int(face.faceIndex))
            #expect(render.drawnFamilyName == "Source Sans 3" && render.drawnStyleName == "Regular")
            #expect(measured.glyphCount == render.glyphIDs.count && render.backend == measured.backend)
            #expect(abs(render.width * 0.75 - measured.width) < 1e-9, "drawn advance = measured width")
            rendered.append(render)
            entries.append(LabelTrace.Entry(label: label, request: request, face: face, measured: measured, render: render))
        }
        // 16 CSS px and a direct 12 pt are the same physical size: same width, same bytes.
        #expect(entries[0].measurement.widthPoints == entries[1].measurement.widthPoints)
        #expect(rendered[0].svg == rendered[1].svg)

        let trace = LabelTrace(resolver: resolver, entries: entries)
        try record(trace: trace, svg: rendered[0].svg, backend: rendered[0].backend)
    }

    /// 16 CSS px stays 16 px in CSS and 16 logical layout points natively, becomes 12 pt
    /// once at the diagram boundary; a direct 12 pt stays 12 pt. A logical layout point is
    /// not a typographic point, and the boundary never converts twice.
    @Test func unitContractCarriesTheSourceUnit() throws {
        let resolver = try FaceResolver.bundled()
        let label = try candidateLabel(resolver: resolver)
        let css = label.request, pt = try directPointRequest(label)
        #expect(css.size == 16 && css.unit == .cssPixel && label.sizePoints == 12)
        #expect(pt.size == 12 && pt.unit == .point && pt.sizePoints == 12)

        let cssUnits = LabelUnits(label.face, request: css)
        let ptUnits = LabelUnits(try resolver.resolve(pt), request: pt)
        #expect(cssUnits == LabelUnits(css: "16px", nativeLayoutPoints: 16, diagramFontSizePoints: 12))
        #expect(ptUnits == LabelUnits(css: "12pt", nativeLayoutPoints: 16, diagramFontSizePoints: 12))

        let cssWidth = try resolver.measure(labelText, script: .latin, with: css).width
        #expect(try resolver.measure(labelText, script: .latin, with: pt).width == cssWidth)

        // Round trip through the diagram boundary: DiagramStyle carries points, and reading
        // them back as points measures the same run (no second × 0.75).
        let style = DiagramBoundary.style(for: label.face)
        try style.validate()
        let back = try FaceRequest(css.query, weight: css.weight, slope: css.slope, size: try #require(style.fontSize), unit: .point)
        #expect(try resolver.measure(labelText, script: .latin, with: back).width == cssWidth)

        // The hazard the boundary prevents: 16 logical layout points read as 16 typographic
        // points draw the label a third too large.
        let misread = try FaceRequest(css.query, weight: css.weight, slope: css.slope, size: cssUnits.nativeLayoutPoints, unit: .point)
        #expect(abs(try resolver.measure(labelText, script: .latin, with: misread).width / cssWidth - 4.0 / 3.0) < 1e-12)

        // This repository's own token carries the same 16 px with its unit; mapping its unit
        // explicitly (only `px` is accepted) gives exactly the candidate request.
        let graphics = try DesignCatalog.bundled().typography("typography.body")
        #expect(graphics.fontSize.value == 16 && graphics.fontSize.unit == "px")
        try #require(graphics.fontSize.unit == "px")
        let body = try #require(FontBindings.candidate().bindings[TokenPath("font.body")])
        let fromGraphics = try FaceRequest(body.query, weight: graphics.fontWeight, slope: body.slope,
                                           size: graphics.fontSize.value, unit: .cssPixel)
        #expect(fromGraphics == css)
    }

    /// A resource with the right name but other bytes, or an exact identity naming another
    /// digest, never satisfies the selection; nothing falls back.
    @Test func wrongDigestCannotSatisfyAnExactSelection() throws {
        let label = try candidateLabel(resolver: try FaceResolver.bundled())

        // 1. Same file name, other bytes: a scratch root whose SourceSans3-Regular.otf holds the Italic.
        let root = FileManager.default.temporaryDirectory.appendingPathComponent("gd-wave2-\(UUID().uuidString)")
        defer { try? FileManager.default.removeItem(at: root) }
        try FileManager.default.createDirectory(at: root.appendingPathComponent("SourceSans3"), withIntermediateDirectories: true)
        try FileManager.default.copyItem(at: FontLibrary.url(of: "SourceSans3/SourceSans3-It.otf"),
                                         to: root.appendingPathComponent("SourceSans3/SourceSans3-Regular.otf"))
        let swapped = try resolver(projection: try bundledProjection(), root: root)
        #expect(throws: FaceSelectionError.invalidFaceBytes(faceID: "source-sans-3/regular", .hashMismatch)) {
            try swapped.resolve(label.request)
        }
        #expect(throws: TextMeasurementError.selection(.invalidFaceBytes(faceID: "source-sans-3/regular", .hashMismatch))) {
            try swapped.measure(labelText, script: .latin, with: label.request)
        }
        #expect(throws: TypographyResolutionError.selection(labelRole, .invalidFaceBytes(faceID: "source-sans-3/regular", .hashMismatch))) {
            try candidateLabel(resolver: swapped)
        }

        // 2. An exact identity naming a digest the family does not hold (one hex digit off).
        let bundled = try FaceResolver.bundled()
        let wrong = String(sourceSansRegular.dropLast()) + "7"
        #expect(throws: GlyphGeometryError.identityNotInFamily(familyID: "source-sans-3", sha256: wrong, faceIndex: 0)) {
            try bundled.outlineFace(.selector("sans.source"), sha256: wrong, faceIndex: 0)
        }
        #expect(throws: GlyphGeometryError.identityNotInFamily(familyID: "source-sans-3", sha256: sourceSansRegular, faceIndex: 1)) {
            try bundled.outlineFace(.selector("sans.source"), sha256: sourceSansRegular, faceIndex: 1)
        }
        #expect(throws: TypographyGraphics.TypographyError.self) {
            try NativeFontProvider(resolver: bundled).snapshot(
                for: TypographyGraphics.FontReference(ref: "sans.source", sha256: wrong), scalars: ["U+004A"])
        }
        // A real face of the same family is a different identity, not a substitute for this label.
        let italic = try bundled.outlineFace(.selector("sans.source"), sha256: sourceSansItalic)
        #expect(italic.face.faceID == "source-sans-3/italic" && italic.face.sha256 != label.face.sha256)
    }

    /// Unknown selectors (including the historical `sans` alias of fonts.json) and source-only
    /// families fail typed at every layer; no other family or platform font is tried.
    @Test func missingAndSourceOnlyFamiliesFailTyped() throws {
        let resolver = try FaceResolver.bundled()
        func request(_ q: FontQuery) throws -> FaceRequest { try FaceRequest(q, size: 16, unit: .cssPixel) }
        #expect(throws: FaceSelectionError.unknown(.selector("sans.missing"))) { try resolver.resolve(request(.selector("sans.missing"))) }
        #expect(throws: FaceSelectionError.unknown(.selector("sans"))) { try resolver.resolve(request(.selector("sans"))) }
        #expect(throws: FaceSelectionError.unknown(.familyID("source-sans"))) { try resolver.resolve(request(.familyID("source-sans"))) }
        #expect(throws: FaceSelectionError.sourceOnly(familyID: "ibm-plex-sans")) { try resolver.resolve(request(.selector("sans.plex"))) }
        #expect(throws: TextMeasurementError.selection(.sourceOnly(familyID: "ibm-plex-sans"))) {
            try resolver.measure(labelText, script: .latin, with: request(.selector("sans.plex")))
        }
        #expect(throws: GlyphGeometryError.selection(.sourceOnly(familyID: "ibm-plex-sans"))) {
            try resolver.outlineFace(.selector("sans.plex"), sha256: sourceSansRegular)
        }

        // Through the theme: the label role rebound to each failing query fails with the role named.
        let theme = try DTCGResolver.typographyCandidate().resolve()
        for (query, error) in [(FontQuery.selector("sans.missing"), FaceSelectionError.unknown(.selector("sans.missing"))),
                               (.selector("sans.plex"), .sourceOnly(familyID: "ibm-plex-sans"))] {
            var bindings = try FontBindings.candidate()
            bindings.bindings[labelRole] = FontBinding(query)
            #expect(throws: TypographyResolutionError.selection(labelRole, error)) {
                try theme.resolveTypography(labelRole, bindings: bindings, resolver: resolver)
            }
        }
        var unbound = try FontBindings.candidate()
        unbound.bindings[labelRole] = nil
        #expect(throws: TypographyResolutionError.unboundRole(labelRole)) {
            try theme.resolveTypography(labelRole, bindings: unbound, resolver: resolver)
        }
    }

    /// Changing the projection state of a family the label does not use (IBM Plex Sans:
    /// source-only → catalogue-only) changes that family's answer and nothing in the label.
    @Test func unrelatedCatalogChangeLeavesTheLabelByteIdentical() throws {
        let bundled = try FaceResolver.bundled()
        var projection = try bundledProjection()
        var families = try #require(projection["families"] as? [[String: Any]])
        let index = try #require(families.firstIndex { $0["familyID"] as? String == "ibm-plex-sans" })
        #expect(families[index]["state"] as? String == "sourceOnly")
        families[index]["state"] = "catalogOnly"
        projection["families"] = families
        let changed = try resolver(projection: projection)

        let plex = try FaceRequest(.selector("sans.plex"), size: 16, unit: .cssPixel)
        #expect(throws: FaceSelectionError.sourceOnly(familyID: "ibm-plex-sans")) { try bundled.resolve(plex) }
        #expect(throws: FaceSelectionError.catalogOnly(familyID: "ibm-plex-sans")) { try changed.resolve(plex) }

        let before = try candidateLabel(resolver: bundled), after = try candidateLabel(resolver: changed)
        #expect(before == after)
        #expect(try bundled.measure(labelText, script: .latin, with: before.request)
                == changed.measure(labelText, script: .latin, with: after.request))
        let a = try LabelRenderer.render(labelText, resolved: before.face, resolver: bundled)
        let b = try LabelRenderer.render(labelText, resolved: after.face, resolver: changed)
        #expect(Data(a.svg.utf8) == Data(b.svg.utf8))
    }
}

/// Writes or checks the committed evidence. The committed files are the Linux
/// (HarfBuzz/FreeType) result; another backend writes to `WAVE2_OUT` for CI upload.
func record(trace: LabelTrace, svg: String, backend: TextShapingBackendName) throws {
    let encoder = JSONEncoder()
    encoder.outputFormatting = [.prettyPrinted, .sortedKeys, .withoutEscapingSlashes]
    let json = try encoder.encode(trace) + Data("\n".utf8)
    let env = ProcessInfo.processInfo.environment
    if let out = env["WAVE2_OUT"] {
        let dir = URL(fileURLWithPath: out).appendingPathComponent(backend.rawValue)
        try FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        try Data(svg.utf8).write(to: dir.appendingPathComponent("\(artifactName).svg"))
        try json.write(to: dir.appendingPathComponent("\(artifactName).trace.json"))
    }
    guard backend == .harfBuzzFreeType else { return }
    let dir = evidenceDirectory.appendingPathComponent(backend.rawValue)
    let svgURL = dir.appendingPathComponent("\(artifactName).svg"), traceURL = dir.appendingPathComponent("\(artifactName).trace.json")
    if env["WAVE2_RECORD"] == "1" {
        try FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
        try Data(svg.utf8).write(to: svgURL)
        try json.write(to: traceURL)
    }
    #expect(try Data(contentsOf: svgURL) == Data(svg.utf8), "committed SVG matches this run")
    #expect(try Data(contentsOf: traceURL) == json, "committed trace matches this run")
}

/// The JSON trace of the witness.
struct LabelTrace: Encodable {
    struct Entry: Encodable {
        struct Selection: Encodable { let kind: String; let value: String; let canonicalSelector: String?; let slope: String }
        struct Face: Encodable {
            let familyID: String, familyVersion: String, faceID: String, sha256: String, faceIndex: UInt32
            let postScriptName: String, weight: Int, unitsPerEm: Int
        }
        struct Input: Encodable { let size: Double; let unit: String }
        struct Measurement: Encodable { let widthPoints: Double; let glyphCount: Int; let backend: String }
        struct Load: Encodable { let target: String; let status: LoadStatus; let sha256: String?; let faceIndex: Int?; let note: String }
        struct Rendering: Encodable {
            let artifact: String, renderer: String, widthCSSPixels: Double, glyphIDs: [Int]
            let drawnFamilyName: String, drawnStyleName: String
        }
        let tokenPath: String
        let tokenDisplayFamily: String
        let selection: Selection
        let requested: Face
        let input: Input
        let finalSizePoints: Double
        let units: LabelUnits
        let measurement: Measurement
        let rendering: Rendering
        let loads: [Load]

        init(label: ResolvedTypography, request: FaceRequest, face: ResolvedFace, measured: TextMeasurement, render: RenderedLabel) {
            tokenPath = label.role.description
            tokenDisplayFamily = label.style.fontFamily
            switch request.query {
            case .selector(let s): selection = Selection(kind: "selector", value: s, canonicalSelector: face.canonicalSelector, slope: request.slope.rawValue)
            case .familyID(let id): selection = Selection(kind: "familyID", value: id, canonicalSelector: face.canonicalSelector, slope: request.slope.rawValue)
            }
            requested = Face(familyID: face.familyID, familyVersion: face.familyVersion, faceID: face.faceID, sha256: face.sha256,
                             faceIndex: face.faceIndex, postScriptName: face.postScriptName, weight: face.weight, unitsPerEm: face.unitsPerEm)
            input = Input(size: request.size, unit: request.unit.rawValue)
            finalSizePoints = face.sizePoints
            units = LabelUnits(face, request: request)
            measurement = Measurement(widthPoints: measured.width, glyphCount: measured.glyphCount, backend: measured.backend.rawValue)
            rendering = Rendering(artifact: "Evidence/\(render.backend.rawValue)/\(artifactName).svg",
                                  renderer: "Typography OutlineFace.shape positions + TypographyGraphics NativeFontProvider outlines → SVG paths",
                                  widthCSSPixels: render.width, glyphIDs: render.glyphIDs,
                                  drawnFamilyName: render.drawnFamilyName, drawnStyleName: render.drawnStyleName)
            let drawn: LoadStatus = render.drawnSHA256 == face.sha256 && render.drawnFaceIndex == Int(face.faceIndex) ? .exact : .substituted
            loads = [
                Load(target: "svg-glyph-paths", status: drawn, sha256: render.drawnSHA256, faceIndex: render.drawnFaceIndex,
                     note: "outlines of the verified bytes (SHA-256 checked on load) drawn as paths; no text element"),
                Load(target: "measurement:\(measured.backend.rawValue)", status: measured.face.sha256 == face.sha256 ? .exact : .substituted,
                     sha256: measured.face.sha256, faceIndex: Int(measured.face.faceIndex), note: "shaped in the verified face bytes"),
                Load(target: "css-text", status: .unverified, sha256: nil, faceIndex: nil,
                     note: "font-family: \"\(label.style.fontFamily)\" at \(LabelUnits(face, request: request).css): the browser chooses the face; not attested"),
            ]
        }
    }
    struct Projection: Encodable { let catalogRevision: String; let catalogCommit: String }
    let witness = "CT-X01 axis label, Swift-Graphics-Design issue #27"
    let text = labelText
    let script = "latin"
    let revisions = revisionTuple
    let projection: Projection
    let entries: [Entry]
    let negativeOutcomes: [String: String]
    /// Observation only, not a mapping: what the candidate resolver answers for each alias
    /// of the historical fonts.json catalogue, which stays untouched.
    let legacyAliasObservations: [String: String]

    init(resolver: FaceResolver, entries: [Entry]) {
        projection = Projection(catalogRevision: resolver.projection.catalogRevision, catalogCommit: resolver.projection.catalogCommit)
        self.entries = entries
        func r(_ q: FontQuery) -> String {
            outcome { try resolver.resolve(FaceRequest(q, size: 16, unit: .cssPixel)).faceID }
        }
        let wrong = String(sourceSansRegular.dropLast()) + "7"
        negativeOutcomes = [
            "unknown selector sans.missing": r(.selector("sans.missing")),
            "source-only selector sans.plex": r(.selector("sans.plex")),
            "exact identity, wrong digest": outcome { try resolver.outlineFace(.selector("sans.source"), sha256: wrong).face.faceID },
            "same-name file with other bytes": "invalidFaceBytes(faceID: source-sans-3/regular, hashMismatch) — see wrongDigestCannotSatisfyAnExactSelection",
        ]
        var legacy: [String: String] = [:]
        if let catalog = try? DesignCatalog.bundled() {
            for f in catalog.fontCandidates { legacy[f.alias] = r(.selector(f.alias)) }
        }
        legacyAliasObservations = legacy
    }
}
