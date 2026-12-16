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
