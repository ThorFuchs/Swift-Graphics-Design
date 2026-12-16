// SPDX-License-Identifier: Apache-2.0
#if !os(WASI)
import Foundation
import GraphicsDesign
import GraphicsDesignSVG

extension Atlas {
    /// Finite independent SVG rasterizer controls. Select only samples whose
    /// nearest pixel-sized neighborhood has the same categorical value.
    /// No assertion about antialiasing at exact primitive boundaries.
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
                    var stable=true
                    for dy in [-0.75,0.0,0.75] { for dx in [-0.75,0.0,0.75] {
                        if try b.channel(at:.init(x:center.x+dx,y:center.y+dy)) != channel { stable=false }
                    }}
                    if stable { samples.append(sample(b.color(for:channel),x:x,y:y)) }
                    if samples.count>=8 { break }
                }
                if samples.count>=8 { break }
            }
            guard !samples.isEmpty else { throw PaintError.invalidResource("no interior witness: "+id) }
            manifest.append(["id":id,"kind":"tile","samples":samples])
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
