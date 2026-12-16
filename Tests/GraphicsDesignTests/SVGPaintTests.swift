// SPDX-License-Identifier: Apache-2.0
import Foundation
import Testing
import GraphicsDesign
import GraphicsDesignSVG
#if canImport(SwiftUI)
import GraphicsDesignApple
#endif

@Test func svgPaintOutputsAndFallback() throws {
    let c=try PaintCatalog.bundled()
    let g=try SVGPaintWriter.swatch(.gradient(c.gradient("ocean")),width:180,height:64)
    #expect(g.fidelity == .vector)
    #expect(g.svg.contains("linearGradient"))
    let r=try SVGPaintWriter.swatch(.gradient(c.gradient("ice")),width:180,height:64)
    #expect(r.svg.contains("radialGradient"))
    let a=try c.gradient("spectrum")
    #expect(throws:SVGPaintError.unsupportedPaint){try SVGPaintWriter.swatch(.gradient(a),width:20,height:20)}
    let sample=try SVGPaintWriter.swatch(.gradient(a),width:20,height:20,policy:.sampledPaint(resolution:16,allowTriangulatedMesh:false))
    #expect(sample.fidelity == .sampledAngular && sample.svg.contains("data:image/png;base64,"))
    let m=try c.mesh("sorbet")
    #expect(throws:SVGPaintError.unsupportedPaint){try SVGPaintWriter.swatch(.mesh(m),width:20,height:20,policy:.sampledPaint(resolution:16,allowTriangulatedMesh:false))}
    let s=try SVGPaintWriter.swatch(.mesh(m),width:20,height:20,policy:.sampledPaint(resolution:16,allowTriangulatedMesh:true))
    #expect(s.fidelity == .triangulatedMeshPreview)
    #expect(throws:SVGPaintError.invalidIdentifier){try SVGPaintWriter.swatch(.mesh(m),width:20,height:20,id:"x\"")}
    #expect(throws:SVGPaintError.invalidPreviewResolution){try SVGPaintWriter.swatch(.mesh(m),width:20,height:20,policy:.sampledPaint(resolution:257,allowTriangulatedMesh:true))}
}

#if canImport(SwiftUI)
@Test func appleMeshConstruction() throws {
    let c=try PaintCatalog.bundled()
    for id in c.meshIDs {
        let mesh=AppleMesh.gradient(try c.mesh(id).grid)
        #expect(mesh.width==3 && mesh.height==3)
    }
}
#endif

@Test func expandedTileBoundsAndExplicitCompactCandidate() throws {
    let c=try PaintCatalog.bundled()
    let refs=["color.named.white","color.named.black","color.named.blue","color.named.red"]
    let tile=try c.resolve(tile:.init(preset:"TIL-0055",channels:refs,cellPx:.init(width:32,height:19.2),
                                      anchorPx:.init(x:-3,y:7),phaseCycles:.init(x:0.125,y:0.25),rotationDegrees:90))
    let vector=try SVGPaintWriter.swatch(.tile(tile),width:72,height:48,id:"tile")
    #expect(vector.fidelity == .vector)
    #expect(vector.svg.contains("clipPath id=\"tile-clip\""))
    #expect(vector.svg.contains("rotate(90.0)"))
    #expect(!vector.svg.contains("<pattern"))
    let compact=try SVGPaintWriter.swatch(.tile(tile),width:72,height:48,tileStrategy:.compactPattern)
    #expect(compact.fidelity == .compactPatternCandidate)
    #expect(compact.svg.contains("<pattern"))
    let small=try c.resolve(tile:.init(preset:"TIL-0002",channels:refs,cellPx:.init(width:0.5,height:0.5)))
    #expect(throws:SVGPaintError.tileExpansionLimit) {
        try SVGPaintWriter.swatch(.tile(small),width:2048,height:2048)
    }
}
