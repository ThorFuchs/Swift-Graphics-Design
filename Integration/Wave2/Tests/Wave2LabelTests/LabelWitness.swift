// SPDX-License-Identifier: Apache-2.0
// The label path of the witness: one exact face, measured by Typography, drawn as SVG
// paths from that face's own outlines. Test support only; not a library API.
import DesignTokens
import DiagramKit
import Foundation
import Typography
import TypographyGraphics

/// Revision tuple the client pins (Package.swift); verify.sh checks the resolution.
let revisionTuple: [String: String] = [
    "swift-fonts": "4173189ef95056d3b37779f17cb385736a3fc991",
    "swift-typography": "119a54f6582539db2d00733ba2d2c924aabbff6d",
    "swift-color": "0.1.1",
    "swift-designtokens": "219b5643d31b863bd5968ae2c147f9481a11013c",
    "swift-diagramkit": "0.3.1",
    "swift-typography-graphics": "2eee05517b16dde9ac4d4880b05633c89b6ec886",
]

/// The size spaces a label passes through. Each value names its own unit; the only
/// conversion between CSS px and typographic points is Typography's (96 px = 72 pt),
/// done once inside `FaceRequest`/`ResolvedFace`.
struct LabelUnits: Codable, Equatable {
    /// CSS keeps the source unit: `16px` stays `16px`, a direct `12pt` stays `12pt`.
    let css: String
    /// Native text views size text in logical layout points, one per CSS reference pixel.
    let nativeLayoutPoints: Double
    /// The typographic diagram boundary: `DiagramStyle.fontSize`, in points.
    let diagramFontSizePoints: Double

    init(css: String, nativeLayoutPoints: Double, diagramFontSizePoints: Double) {
        self.css = css
        self.nativeLayoutPoints = nativeLayoutPoints
        self.diagramFontSizePoints = diagramFontSizePoints
    }

    init(_ resolved: ResolvedFace, request: FaceRequest) {
        switch request.unit {
        case .cssPixel:
            css = "\(format(request.size))px"
            nativeLayoutPoints = request.size
        case .point:
            css = "\(format(request.size))pt"
            nativeLayoutPoints = request.size / 0.75
        }
        diagramFontSizePoints = DiagramBoundary.style(for: resolved).fontSize!
    }
}

/// The typographic diagram boundary. It accepts only a resolved face, never a bare
/// number, so a logical layout point cannot enter as a typographic point and a value
/// that is already in points is never converted again.
enum DiagramBoundary {
    static func style(for face: ResolvedFace) -> DiagramStyle {
        DiagramStyle(fontFamily: nil, fontSize: face.sizePoints)
    }
}

/// How the target loaded the face: exact (verified digest and index of the bytes
/// drawn), substituted (another face drew), unverified (the target picks a face we
/// cannot attest, e.g. CSS `font-family` text in a browser).
enum LoadStatus: String, Codable { case exact, substituted, unverified }

struct RenderedLabel {
    let svg: String
    let width: Double
    let glyphIDs: [Int]
    let backend: TextShapingBackendName
    /// Digest/index of the face whose outlines were drawn (from the native snapshot).
    let drawnSHA256: String
    let drawnFaceIndex: Int
    let drawnFamilyName: String
    let drawnStyleName: String
}

enum LabelRenderer {
    /// Shape `text` in the exact face (digest + index) of `resolved`, take each glyph's
    /// outline from the native snapshot of that same identity, and place it by the
    /// shaped advances. SVG user units are CSS px; the size comes from the resolved
    /// face's points (px = pt / 0.75), so a 16 px and a 12 pt request draw identically.
    static func render(_ text: String, resolved: ResolvedFace, resolver: FaceResolver) throws -> RenderedLabel {
        let (ref, namespace): (String, NativeFontProvider.ReferenceNamespace) = switch resolved.query {
        case .selector(let s): (s, .selector)
        case .familyID(let id): (id, .familyID)
        }
        let outlineFace = try resolver.outlineFace(resolved.query, sha256: resolved.sha256, faceIndex: resolved.faceIndex)
        let run = try outlineFace.shape(text, script: .latin)
        var scalarAt: [Int: Unicode.Scalar] = [:], offset = 0
        for s in text.unicodeScalars { scalarAt[offset] = s; offset += s.utf8.count }
        let codes = Array(Set(text.unicodeScalars.filter { $0 != " " })).sorted { $0.value < $1.value }
            .map { String(format: "U+%04X", $0.value) }
        let provider = NativeFontProvider(resolver: resolver, namespace: namespace)
        let snapshot = try provider.snapshot(
            for: TypographyGraphics.FontReference(ref: ref, sha256: resolved.sha256, faceIndex: Int(resolved.faceIndex)),
            scalars: codes)
        let byScalar = Dictionary(uniqueKeysWithValues: snapshot.glyphs.map { ($0.scalar, $0) })

        let px = resolved.sizePoints / 0.75
        let scale = px / Double(snapshot.unitsPerEm)
        let baseline = snapshot.ascender * scale
        let height = (snapshot.ascender - snapshot.descender) * scale
        var pen = 0.0, paths: [String] = [], ids: [Int] = []
        for g in run.glyphs {
            guard let scalar = scalarAt[g.cluster] else { throw LabelError.unmappedCluster(g.cluster) }
            ids.append(Int(g.glyphID))
            if scalar != " " {
                let code = String(format: "U+%04X", scalar.value)
                // The shaped glyph must be the snapshot's glyph: no substitution between layers.
                guard let glyph = byScalar[code], glyph.glyphID == Int(g.glyphID) else {
                    throw LabelError.glyphMismatch(code)
                }
                let ox = (pen + g.xOffset) * scale, oy = baseline - g.yOffset * scale
                var d = ""
                for c in glyph.outline {
                    let pts = c.points.map { "\(format(ox + $0.x * scale)) \(format(oy - $0.y * scale))" }
                    switch c.kind {
                    case .move: d += "M" + pts[0]
                    case .line: d += "L" + pts[0]
                    case .quadratic: d += "Q" + pts.joined(separator: " ")
                    case .cubic: d += "C" + pts.joined(separator: " ")
                    case .close: d += "Z"
                    }
                }
                paths.append("<path data-glyph=\"\(g.glyphID)\" data-scalar=\"\(code)\" d=\"\(d)\"/>")
            }
            pen += g.xAdvance
        }
        let width = run.advance * scale
        let svg = """
        <svg xmlns="http://www.w3.org/2000/svg" width="\(format(width))" height="\(format(height))" \
        viewBox="0 0 \(format(width)) \(format(height))" data-face-id="\(resolved.faceID)" \
        data-sha256="\(snapshot.identity.sha256)" data-face-index="\(snapshot.identity.faceIndex)" data-css-px="\(format(px))">
        <title>\(text)</title>
        <g fill="#1F2328">
        \(paths.joined(separator: "\n"))
        </g>
        </svg>

        """
        return RenderedLabel(svg: svg, width: width, glyphIDs: ids, backend: run.backend,
                             drawnSHA256: snapshot.identity.sha256, drawnFaceIndex: snapshot.identity.faceIndex,
                             drawnFamilyName: snapshot.family, drawnStyleName: snapshot.style)
    }
}

enum LabelError: Error { case unmappedCluster(Int), glyphMismatch(String) }

/// Fixed three decimals, trailing zeros trimmed, no `-0`: identical bytes for identical geometry.
func format(_ v: Double) -> String {
    var s = String(format: "%.3f", v)
    while s.hasSuffix("0") { s.removeLast() }
    if s.hasSuffix(".") { s.removeLast() }
    return s == "-0" ? "0" : s
}
