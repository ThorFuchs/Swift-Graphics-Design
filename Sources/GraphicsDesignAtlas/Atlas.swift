// SPDX-License-Identifier: Apache-2.0
import Foundation
import GraphicsDesign
import GraphicsDesignSVG

@main struct Atlas {
    struct Entry {
        let label, detail, artwork:String
    }
    struct Page {
        let id,title:String
        let entries:[Entry]
    }
    static func esc(_ s:String)->String {
        s.replacingOccurrences(of:"&",with:"&amp;").replacingOccurrences(of:"<",with:"&lt;")
            .replacingOccurrences(of:">",with:"&gt;").replacingOccurrences(of:"\"",with:"&quot;")
    }
    static func swatch(_ c:SRGBColor,id:String) throws -> String {
        try SVGPaintWriter.swatch(.solid(c),width:180,height:64,id:id).svg
    }
    static func main() throws {
        let d=try DesignCatalog.bundled(),p=try PaintCatalog.bundled()
        let args=Array(CommandLine.arguments.dropFirst())
        if args == ["--smoke"] {
            let g=try p.gradient("aurora")
            _=try g.color(at:.init(x:0.5,y:0.5),in:PaintFrame(width:1,height:1))
            let t=try p.resolve(tile:.init(preset:"dots.bold",channels:["color.named.white","color.named.black","color.named.black","color.named.black"],cellPx:.init(width:12,height:12)))
            guard try t.channel(at:.init(x:6,y:6)) == .primary,
                  p.tilePresets.count==58,d.namedColorNames.count==149 else { throw PaintError.invalidResource("smoke") }
            _=try SVGPaintWriter.swatch(.tile(t),width:40,height:40)
            let mesh=try p.mesh("seeded-studio")
            _=try mesh.grid.triangulatedPreview(at:.init(x:0.5,y:0.5))
            let preview=try SVGPaintWriter.swatch(.mesh(mesh),width:32,height:32,policy:.sampledPaint(resolution:16,allowTriangulatedMesh:true))
            guard preview.svg.contains("data:image/png;base64,") else { throw PaintError.invalidResource("preview smoke") }
            print("GD_R3_SMOKE_PASS tokens=\(d.tokenCount) tiles=\(p.tilePresets.count) gradients=\(p.gradientIDs.count) meshes=\(p.meshIDs.count)")
            return
        }
        #if os(WASI)
        throw PaintError.invalidBinding("WASI supports --smoke only; host atlas file export is not admitted")
        #else
        guard args.count==1 else { throw PaintError.invalidBinding("usage: graphics-design-atlas <new-output-directory> | --smoke") }
        let url=URL(fileURLWithPath:args[0],isDirectory:true)
        guard !FileManager.default.fileExists(atPath:url.path) else { throw PaintError.invalidBinding("output exists") }
        var pages:[Page]=[]
        let named=try d.namedColorNames.enumerated().map { i,n in
            let c=try d.namedColor(n)
            return Entry(label:n,detail:c.alpha==0 ? "alpha 0":c.hexRGB,artwork:try swatch(c,id:"named\(i)"))
        }
        pages.append(.init(id:"named-colors",title:"Named colors",entries:named))
        let steps=[50,100,200,300,400,500,600,700,800,900,950]
        var ramps:[Entry]=[]
        for f in d.rampFamilies { for s in steps {
            let c=try d.color("color.ramp.\(f).\(s)")
            ramps.append(.init(label:"\(f).\(s)",detail:c.hexRGB,artwork:try swatch(c,id:"ramp\(ramps.count)")))
        }}
        pages.append(.init(id:"ramps",title:"Color ramps",entries:ramps))
        let palettes=try d.paletteIDs.map { id in
            let cs=try d.palette(id)
            let w=180.0/Double(cs.count)
            let svg="<svg width=\"180\" height=\"64\" viewBox=\"0 0 180 64\">"+cs.enumerated().map { i,c in
                "<rect x=\"\(Double(i)*w)\" width=\"\(w)\" height=\"64\" fill=\"\(c.hexRGB)\"/>"
            }.joined()+"</svg>"
            return Entry(label:id,detail:"\(cs.count) colors · 8-bit preview",artwork:svg)
        }
        pages.append(.init(id:"palettes",title:"Palettes",entries:palettes))
        var dims:[Entry]=[]
        for family in ["font","space","stroke","marker","radius"] { for size in ["2xs","xs","s","m","l","xl","2xl"] {
            let v=try d.dimension("dimension.\(family).\(size)").value
            let art:String
            switch family {
            case "font": art="<text x=\"8\" y=\"44\" font-size=\"\(v)\">Aa 123</text>"
            case "stroke": art="<line x1=\"8\" y1=\"32\" x2=\"172\" y2=\"32\" stroke=\"#34495A\" stroke-width=\"\(v)\"/>"
            case "marker": art="<circle cx=\"90\" cy=\"32\" r=\"\(v/2)\" fill=\"#34495A\"/>"
            case "radius": art="<rect x=\"18\" y=\"8\" width=\"144\" height=\"48\" rx=\"\(v)\" fill=\"#34495A\"/>"
            default: art="<rect x=\"8\" y=\"16\" width=\"\(v)\" height=\"32\" fill=\"#34495A\"/>"
            }
            dims.append(.init(label:"\(family).\(size)",detail:"\(v) px",artwork:"<svg width=\"180\" height=\"64\">"+art+"</svg>"))
        }}
        pages.append(.init(id:"dimensions",title:"Dimension scales",entries:dims))
        pages.append(.init(id:"font-candidates",title:"Font identities — metadata only",entries:d.fontCandidates.map {
            .init(label:$0.family,detail:$0.alias+" · "+$0.tier,artwork:"<svg width=\"180\" height=\"64\"><text x=\"8\" y=\"30\" font-size=\"12\">Candidate, not installed</text></svg>")
        }))
        let colors=["color.named.white","color.ramp.slate.700","color.ramp.teal.500","color.ramp.amber.400"]
        let tiles=try p.tilePresets.enumerated().map { i,t in
            let size=PaintSize(width:t.previewCellPoints.width*4/3,height:t.previewCellPoints.height*4/3)
            let b=try p.resolve(tile:.init(preset:t.id,channels:colors,cellPx:size))
            return Entry(label:t.key,detail:t.id+" · "+t.family,artwork:try SVGPaintWriter.swatch(.tile(b),width:180,height:64,id:"tile\(i)").svg)
        }
        pages.append(.init(id:"tiles",title:"58 original tile programs",entries:tiles))
        let gradients=try p.gradientIDs.enumerated().map { i,id in
            let s=try SVGPaintWriter.swatch(.gradient(p.gradient(id)),width:180,height:64,id:"grad\(i)",policy:.sampledPaint(resolution:96,allowTriangulatedMesh:false))
            return Entry(label:id,detail:s.fidelity.rawValue,artwork:s.svg)
        }
        pages.append(.init(id:"gradients",title:"Gradient fields",entries:gradients))
        let meshes=try p.meshIDs.enumerated().map { i,id in
            let s=try SVGPaintWriter.swatch(.mesh(p.mesh(id)),width:180,height:64,id:"mesh\(i)",policy:.sampledPaint(resolution:128,allowTriangulatedMesh:true))
            return Entry(label:id,detail:s.fidelity.rawValue,artwork:s.svg)
        }
        pages.append(.init(id:"meshes",title:"Mesh previews — triangulated, not smooth Apple patches",entries:meshes))
        let styles=try DrawingStyleID.allCases.map { id in
            let vs=[PaintPoint(x:8,y:52),.init(x:56,y:14),.init(x:112,y:48),.init(x:172,y:12)]
            let art:String
            switch try p.drawingStyle(id) {
            case .precise:
                art="<polyline points=\""+vs.map{"\($0.x),\($0.y)"}.joined(separator:" ")+"\" fill=\"none\" stroke=\"#34495A\" stroke-width=\"1.5\"/>"
            case .sketch(let style):
                art=try SketchGeometry.strokes(vertices:vs,style:style).map { pass in
                    let a=pass[0].start
                    let path="M \(a.x) \(a.y) "+pass.map{"C \($0.control1.x) \($0.control1.y) \($0.control2.x) \($0.control2.y) \($0.end.x) \($0.end.y)"}.joined(separator:" ")
                    return "<path d=\"\(path)\" fill=\"none\" stroke=\"#34495A\" stroke-width=\"1\"/>"
                }.joined()
            }
            return Entry(label:id.rawValue,detail:"stroke only · fixed vertices",artwork:"<svg width=\"180\" height=\"64\">"+art+"</svg>")
        }
        pages.append(.init(id:"drawing-styles",title:"Drawing styles — stroke geometry only",entries:styles))
        try FileManager.default.createDirectory(at:url,withIntermediateDirectories:false)
        var counts:[String:Int]=[:]
        for page in pages {
            counts[page.id]=page.entries.count
            let width=840, height=86+((page.entries.count+3)/4)*112
            var svg="<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"\(width)\" height=\"\(height)\" viewBox=\"0 0 \(width) \(height)\"><rect width=\"100%\" height=\"100%\" fill=\"#F7F5EF\"/><g font-family=\"sans-serif\" fill=\"#26333A\"><text x=\"20\" y=\"32\" font-size=\"22\" font-weight=\"bold\">\(esc(page.title))</text><text x=\"20\" y=\"52\" font-size=\"11\">GD-R3 · generated reference candidate · \(page.entries.count) entries</text>"
            for (i,e) in page.entries.enumerated() {
                let x=20+(i%4)*205,y=70+(i/4)*112
                svg += "<g transform=\"translate(\(x) \(y))\" data-entry=\"\(i)\"><rect width=\"180\" height=\"64\" fill=\"white\"/>"+e.artwork+"<rect width=\"180\" height=\"64\" fill=\"none\" stroke=\"#C5C6C1\" stroke-width=\"0.7\"/><text y=\"80\" font-size=\"11\" font-weight=\"bold\">\(esc(e.label))</text><text y=\"94\" font-size=\"9\">\(esc(e.detail))</text></g>"
            }
            svg += "</g></svg>\n"
            try Data(svg.utf8).write(to:url.appendingPathComponent(page.id+".svg"),options:.atomic)
        }
        let receipt=try JSONSerialization.data(withJSONObject:["profile":"GD-R3-reference-candidate","pages":counts,"fontAdmission":false,"smoothMeshAdmission":false,"rendererAdmission":false],options:[.prettyPrinted,.sortedKeys])
        try receipt.write(to:url.appendingPathComponent("receipt.json"),options:.atomic)
        try writeWitnesses(p, to: url)
        print("GD_R3_ATLAS_GENERATED pages=\(pages.count) entries=\(counts.values.reduce(0,+))")
        #endif
    }
}
