// SPDX-License-Identifier: Apache-2.0
#if !os(WASI)
import Foundation
import GraphicsDesign
import GraphicsDesignSVG

extension Atlas {
    /// Segment/closed box intersection via slab clipping. Conservative at
    /// floating-point boundaries; no sampling grid can miss a thin grout gap.
    private static func intersects(_ a:PaintPoint,_ b:PaintPoint,_ box:(Double,Double,Double,Double))->Bool {
        var t0=0.0,t1=1.0
        for (z,d,lo,hi) in [(a.x,b.x-a.x,box.0,box.2),(a.y,b.y-a.y,box.1,box.3)] {
            if d==0 {
                if z<lo || z>hi {return false}
            } else {
                let u=(lo-z)/d,v=(hi-z)/d
                t0=max(t0,min(u,v));t1=min(t1,max(u,v))
                if t0>t1 {return false}
            }
        }
        return true
    }
    private static func boundaryIntersects(_ primitive:TilePrimitive,_ box:(Double,Double,Double,Double))->Bool {
        let v:[PaintPoint]
        switch primitive {
        case .rectangle(let o,let s):
            v=[o,.init(x:o.x+s.width,y:o.y),.init(x:o.x+s.width,y:o.y+s.height),.init(x:o.x,y:o.y+s.height)]
        case .circle(let c,let r):
            let nx=max(0,max(box.0-c.x,c.x-box.2)),ny=max(0,max(box.1-c.y,c.y-box.3))
            let fx=max(abs(c.x-box.0),abs(c.x-box.2)),fy=max(abs(c.y-box.1),abs(c.y-box.3))
            return nx*nx+ny*ny<=r*r && r*r<=fx*fx+fy*fy
        case .polygon(let points):v=points
        }
        return v.indices.contains {intersects(v[$0],v[($0+1)%v.count],box)}
    }
    /// A closed 1.5 px square encloses the 1 px pixel footprint. Axis-aligned
    /// test bindings only. Check *all* translated primitive boundaries rather
    /// than sample nine points (which missed narrow same-channel grout gaps).
    private static func stableInterior(_ t:ResolvedTilePaint,_ center:PaintPoint)->Bool {
        precondition(t.rotationDegrees==0)
        let u=(center.x-t.anchorPx.x)/t.cellPx.width+t.phaseCycles.x
        let v=(center.y-t.anchorPx.y)/t.cellPx.height+t.phaseCycles.y
        let x=u-floor(u),y=v-floor(v),rx=0.75/t.cellPx.width,ry=0.75/t.cellPx.height
        for op in t.preset.operations {for j in -2...2 {for i in -2...2 {
            let dx=Double(i),dy=Double(j)
            if boundaryIntersects(op.primitive,(x-rx-dx,y-ry-dy,x+rx-dx,y+ry-dy)) {return false}
        }}}
        return true
    }
    /// Finite independent SVG rasterizer controls, including fixed coverage
    /// regressions for the original eleven discrepancies.
    static func writeWitnesses(_ p:PaintCatalog,to root:URL) throws {
        let dir=root.appendingPathComponent("witnesses",isDirectory:true)
        try FileManager.default.createDirectory(at:dir,withIntermediateDirectories:false)
        var manifest:[[String:Any]]=[]
        let width=72,height=48
        func sample(_ c:SRGBColor,x:Int,y:Int)->[String:Any] {
            ["x":x,"y":y,"rgba":(c.components+[c.alpha]).map{Int(($0*255).rounded())}]
        }
        let refs=["color.named.white","color.named.black","color.named.blue","color.named.red"]
        for (i,t) in p.tilePresets.enumerated() {
            let b=try p.resolve(tile:.init(preset:t.id,channels:refs,
                cellPx:.init(width:32,height:32*t.previewCellPoints.height/t.previewCellPoints.width),
                anchorPx:.init(x:2,y:3),phaseCycles:.init(x:0.125,y:0.25)))
            let id="tile-\(i+1)"
            let s=try SVGPaintWriter.swatch(.tile(b),width:width,height:height,id:"witness")
            try Data(s.svg.utf8).write(to:dir.appendingPathComponent(id+".svg"),options:.atomic)
            var samples:[[String:Any]]=[]
            for y in stride(from:3,to:height-3,by:4) {
                for x in stride(from:3,to:width-3,by:4) {
                    let center=PaintPoint(x:Double(x)+0.5,y:Double(y)+0.5)
                    let channel=try b.channel(at:center)
                    if stableInterior(b,center) {samples.append(sample(b.color(for:channel),x:x,y:y))}
                    if samples.count>=8 { break }
                }
                if samples.count>=8 { break }
            }
            guard samples.count==8 else {throw PaintError.invalidResource("incomplete interior witnesses: "+id)}
            // Keep the original discrepant pixels independently. For herringbone
            // y=3, the white grout spans y=2.76...3.24; 0.24 of pixel [3,4)
            // is white, the rest black (same-channel pieces), round(255*.24)=61.
            // Meander's corresponding footprints are entirely opaque white.
            var coverage:[[String:Any]]=[]
            if t.id=="TIL-0039" {
                coverage=[7,11,39,43].map {["x":$0,"y":3,"rgba":[61,61,61,255]]}
            } else if t.id=="TIL-0055" {
                coverage=[3,7,11,15,27,31,35].map {["x":$0,"y":3,"rgba":[255,255,255,255]]}
            }
            manifest.append(["id":id,"kind":"tile","samples":samples,"coverageSamples":coverage])
        }
        // Non-square frame, interior samples away from the pad/seam.
        for id in ["ocean","ice"] {
            let g=try p.gradient(id)
            let s=try SVGPaintWriter.swatch(.gradient(g),width:width,height:height,id:"witness")
            try Data(s.svg.utf8).write(to:dir.appendingPathComponent(id+".svg"),options:.atomic)
            let frame=try PaintFrame(width:Double(width),height:Double(height))
            let coords=[(15,9),(35,23),(56,38),(53,13),(18,35)]
            let samples=try coords.map{x,y in
                sample(try g.color(at:.init(x:Double(x)+0.5,y:Double(y)+0.5),in:frame),x:x,y:y)
            }
            manifest.append(["id":id,"kind":"gradient","samples":samples])
        }
        let data=try JSONSerialization.data(withJSONObject:manifest,options:[.prettyPrinted,.sortedKeys])
        try data.write(to:dir.appendingPathComponent("manifest.json"),options:.atomic)
    }
}
#endif
