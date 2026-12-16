// SPDX-License-Identifier: Apache-2.0
import Foundation
import Testing
import GraphicsDesign

@Test func gradientFields() throws {
    let c=try PaintCatalog.bundled(),f=try PaintFrame(x:10,y:20,width:200,height:100)
    let g=try c.gradient("ocean")
    #expect(try g.color(at:.init(x:10,y:20),in:f)==g.sample(at:0))
    #expect(try g.color(at:.init(x:110,y:70),in:f)==g.sample(at:0.5))
    #expect(try g.color(at:.init(x:310,y:220),in:f)==g.sample(at:1))
    let r=try c.gradient("ice")
    #expect(try r.color(at:.init(x:110,y:70),in:f)==r.sample(at:0))
    #expect(try r.color(at:.init(x:210,y:70),in:f)==r.sample(at:1))
    let a=try c.gradient("spectrum")
    #expect(try a.color(at:.init(x:210,y:70),in:f)==a.sample(at:0))
    #expect(try a.color(at:.init(x:110,y:120),in:f)==a.sample(at:0.25))
    #expect(try a.color(at:.init(x:10,y:70),in:f)==a.sample(at:0.5))
    #expect(try a.color(at:.init(x:110,y:20),in:f)==a.sample(at:0.75))
    #expect(throws:PaintError.invalidSamplePosition){try a.color(at:.init(x:.nan,y:0),in:f)}
    #expect(throws:PaintError.invalidBinding("field frame")){try PaintFrame(width:0,height:1)}
}

@Test func tileFieldsAndRepeat() throws {
    let c=try PaintCatalog.bundled()
    let colors=["color.named.white","color.named.black","color.named.blue","color.named.red"]
    for t in c.tilePresets {
        let b=try c.resolve(tile:.init(preset:t.id,channels:colors,cellPx:.init(width:16,height:32)))
        for (x,y) in [(2.25,3.75),(6.125,7.625),(12.375,22.125)] {
            let s=try b.channel(at:.init(x:x,y:y))
            #expect(try b.channel(at:.init(x:x+32,y:y-64))==s)
        }
    }
    let b=try c.resolve(tile:.init(preset:"dots.bold",channels:colors,cellPx:.init(width:16,height:32),anchorPx:.init(x:10,y:20),rotationDegrees:90))
    #expect(try b.channel(at:.init(x:-6,y:28)) == .primary)
    #expect(try b.channel(at:.init(x:10,y:20)) == .background)
    let phase=try c.resolve(tile:.init(preset:"dots.bold",channels:colors,cellPx:.init(width:16,height:32),phaseCycles:.init(x:0.5,y:0.5)))
    #expect(try phase.channel(at:.init(x:0,y:0)) == .primary)
    let ring=try c.resolve(tile:.init(preset:"curves.rings",channels:colors,cellPx:.init(width:16,height:16)))
    #expect(try ring.channel(at:.init(x:8,y:8)) == .background)
    let grid=try c.resolve(tile:.init(preset:"grids.square",channels:colors,cellPx:.init(width:16,height:16)))
    #expect(try grid.channel(at:.init(x:15.9,y:8)) == .primary)
    #expect(throws:PaintError.invalidSamplePosition){try grid.channel(at:.init(x:.infinity,y:0))}
}

@Test func meshAndSketchFields() throws {
    let c=try PaintCatalog.bundled()
    for id in c.meshIDs {
        let m=try c.mesh(id).grid
        for (p,color) in zip(m.points,m.colors) {
            let got=try m.triangulatedPreview(at:p)
            #expect(zip(got.components,color.components).allSatisfy{abs($0.0-$0.1)<1e-12})
        }
        #expect(try m.triangulatedPreview(at:.init(x:-1,y:0)) == m.background)
    }
    guard case .sketch(let style)=try c.drawingStyle(.sketchNotebook) else { Issue.record("style");return }
    let points=[PaintPoint(x:0,y:0),.init(x:100,y:0),.init(x:100,y:100)]
    let a=try SketchGeometry.strokes(vertices:points,style:style)
    #expect(a == (try SketchGeometry.strokes(vertices:points,style:style)))
    #expect(a.count==style.passes)
    for pass in a {
        #expect(pass[0].start==points[0] && pass[0].end==points[1] && pass[1].start==points[1] && pass[1].end==points[2])
        #expect(abs(pass[0].control1.y)<=style.spreadPx)
        #expect(abs(pass[1].control2.x-100)<=style.spreadPx)
    }
    #expect(throws:PaintError.invalidBinding("sketch segment")){try SketchGeometry.strokes(vertices:[points[0],points[0]],style:style)}
}
