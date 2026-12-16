// SPDX-License-Identifier: Apache-2.0
import Foundation
import GraphicsDesign

public enum SVGPaintError: Error, Equatable, Sendable {
    case invalidFrame, invalidIdentifier, unsupportedPaint, invalidPreviewResolution
}
public enum SVGPaintPolicy: Equatable, Sendable {
    case vectorOnly
    /// Explicit paint-only raster; mesh requires a separate approximation opt-in.
    case sampledPaint(resolution:Int, allowTriangulatedMesh:Bool)
}
public enum SVGPaintFidelity: String, Sendable {
    case vector, sampledAngular, triangulatedMeshPreview
}
public struct SVGPaintSwatch: Sendable {
    public let svg: String
    public let fidelity: SVGPaintFidelity
}

/// Emits generated, closed paint swatches. No parser or arbitrary markup input.
public enum SVGPaintWriter {
    static func rgb(_ c:SRGBColor)->String {
        "rgb(" + c.components.map { String($0*100)+"%" }.joined(separator:",") + ")"
    }
    static func fill(_ c:SRGBColor)->String {
        "fill=\"\(rgb(c))\" fill-opacity=\"\(c.alpha)\""
    }
    static func point(_ p:PaintPoint)->String { "\(p.x),\(p.y)" }
    static func primitive(_ p:TilePrimitive, color:SRGBColor)->String {
        let f=fill(color)
        switch p {
        case .rectangle(let o,let s):
            return "<rect x=\"\(o.x)\" y=\"\(o.y)\" width=\"\(s.width)\" height=\"\(s.height)\" \(f)/>"
        case .circle(let c,let r):
            return "<circle cx=\"\(c.x)\" cy=\"\(c.y)\" r=\"\(r)\" \(f)/>"
        case .polygon(let vs):
            return "<polygon points=\"\(vs.map(point).joined(separator:" "))\" fill-rule=\"evenodd\" \(f)/>"
        }
    }
    private static func bounds(_ p:TilePrimitive)->(Double,Double,Double,Double) {
        switch p {
        case .rectangle(let o,let s): return (o.x,o.y,o.x+s.width,o.y+s.height)
        case .circle(let c,let r): return (c.x-r,c.y-r,c.x+r,c.y+r)
        case .polygon(let v):
            return (v.map(\.x).min()!,v.map(\.y).min()!,v.map(\.x).max()!,v.map(\.y).max()!)
        }
    }
    /// Caller supplies a unique ID when composing documents. Logical px.
    public static func swatch(_ paint:ResolvedPaint,width:Int,height:Int,id:String="paint",
                              opacity:Double=1,policy:SVGPaintPolicy = .vectorOnly) throws -> SVGPaintSwatch {
        guard (1...2048).contains(width),(1...2048).contains(height),opacity.isFinite,(0...1).contains(opacity)
        else { throw SVGPaintError.invalidFrame }
        guard !id.isEmpty,id.utf8.count<=64,id.utf8.first.map({(65...90).contains($0)||(97...122).contains($0)})==true,
              id.utf8.allSatisfy({(65...90).contains($0)||(97...122).contains($0)||(48...57).contains($0)||$0==45||$0==95})
        else { throw SVGPaintError.invalidIdentifier }
        let rect="<rect width=\"\(width)\" height=\"\(height)\""
        let start="<svg xmlns=\"http://www.w3.org/2000/svg\" xmlns:xlink=\"http://www.w3.org/1999/xlink\" width=\"\(width)\" height=\"\(height)\" viewBox=\"0 0 \(width) \(height)\">"
        func result(_ body:String,_ fidelity:SVGPaintFidelity = .vector)->SVGPaintSwatch {
            .init(svg:start+"<g opacity=\"\(opacity)\">"+body+"</g></svg>",fidelity:fidelity)
        }
        switch paint {
        case .solid(let c): return result(rect+" "+fill(c)+"/>")
        case .tile(let t):
            let w=t.cellPx.width,h=t.cellPx.height
            guard w>=0.5,h>=0.5 else { throw SVGPaintError.unsupportedPaint }
            let tr="translate(\(t.anchorPx.x) \(t.anchorPx.y)) rotate(\(t.rotationDegrees)) translate(\(-w*t.phaseCycles.x) \(-h*t.phaseCycles.y))"
            var content="<rect width=\"1\" height=\"1\" "+fill(t.color(for:.background))+"/>"
            // Wrap each operation before advancing, preserving last-paint-wins.
            for op in t.preset.operations {
                let shape=primitive(op.primitive,color:t.color(for:op.channel))
                let (x0,y0,x1,y1)=bounds(op.primitive)
                for j in -2...2 { for i in -2...2 {
                    // Copies entirely outside the repeat cell cannot paint it.
                    guard x1+Double(i)>0,x0+Double(i)<1,y1+Double(j)>0,y0+Double(j)<1 else { continue }
                    content += "<g transform=\"translate(\(i) \(j))\">"+shape+"</g>"
                }}
            }
            let defs="<defs><pattern id=\"\(id)\" patternUnits=\"userSpaceOnUse\" x=\"0\" y=\"0\" width=\"\(w)\" height=\"\(h)\" viewBox=\"0 0 1 1\" preserveAspectRatio=\"none\" overflow=\"hidden\" patternTransform=\"\(tr)\">"+content+"</pattern></defs>"
            return result(defs+rect+" "+fill(t.color(for:.background))+"/>"+rect+" fill=\"url(#\(id))\"/>")
        case .gradient(let g):
            // Only the curated opaque ramp subset is admitted to this lowering.
            guard g.stops.allSatisfy({$0.color.alpha==1}) else { throw SVGPaintError.unsupportedPaint }
            let tag:String, geometry:String
            switch g.geometry {
            case .linear(let a,let b):
                tag="linearGradient";geometry="x1=\"\(a.x)\" y1=\"\(a.y)\" x2=\"\(b.x)\" y2=\"\(b.y)\""
            case .radial(let c,let a,let b):
                guard a==0 else { throw SVGPaintError.unsupportedPaint }
                tag="radialGradient";geometry="cx=\"\(c.x)\" cy=\"\(c.y)\" r=\"\(b)\""
            case .angular:
                return try sampled(paint,width:width,height:height,policy:policy,opacity:opacity,start:start)
            }
            let stops=g.stops.map { "<stop offset=\"\($0.position)\" stop-color=\"\(rgb($0.color))\"/>" }.joined()
            let defs="<defs><\(tag) id=\"\(id)\" gradientUnits=\"objectBoundingBox\" color-interpolation=\"sRGB\" spreadMethod=\"pad\" \(geometry)>"+stops+"</\(tag)></defs>"
            return result(defs+rect+" fill=\"url(#\(id))\"/>")
        case .mesh:
            return try sampled(paint,width:width,height:height,policy:policy,opacity:opacity,start:start)
        }
    }
    private static func sampled(_ paint:ResolvedPaint,width:Int,height:Int,policy:SVGPaintPolicy,
                                opacity:Double,start:String) throws -> SVGPaintSwatch {
        guard case .sampledPaint(let n,let meshAllowed)=policy else { throw SVGPaintError.unsupportedPaint }
        guard (8...256).contains(n) else { throw SVGPaintError.invalidPreviewResolution }
        let frame=try PaintFrame(width:1,height:1)
        let fidelity:SVGPaintFidelity
        switch paint {
        case .gradient: fidelity = .sampledAngular
        case .mesh: guard meshAllowed else { throw SVGPaintError.unsupportedPaint }; fidelity = .triangulatedMeshPreview
        default: throw SVGPaintError.unsupportedPaint
        }
        var raw:[UInt8]=[]
        for y in 0..<n {
            raw.append(0)
            for x in 0..<n {
                let p=PaintPoint(x:(Double(x)+0.5)/Double(n),y:(Double(y)+0.5)/Double(n))
                let c:SRGBColor
                switch paint {
                case .gradient(let g): c=try g.color(at:p,in:frame)
                case .mesh(let m): c=try m.grid.triangulatedPreview(at:p)
                default: throw SVGPaintError.unsupportedPaint
                }
                raw += (c.components+[c.alpha]).map { UInt8(($0*255).rounded()) }
            }
        }
        let png=PreviewPNG.encode(size:n,scanlines:raw)
        let body="<image width=\"\(width)\" height=\"\(height)\" preserveAspectRatio=\"none\" opacity=\"\(opacity)\" xlink:href=\"data:image/png;base64,\(Data(png).base64EncodedString())\"/>"
        return .init(svg:start+body+"</svg>",fidelity:fidelity)
    }
}

/// Bounded RGBA PNG with stored DEFLATE blocks, no platform image APIs.
enum PreviewPNG {
    static func be(_ v:UInt32)->[UInt8] { [UInt8(truncatingIfNeeded:v>>24),UInt8(truncatingIfNeeded:v>>16),UInt8(truncatingIfNeeded:v>>8),UInt8(truncatingIfNeeded:v)] }
    static func crc(_ bytes:[UInt8])->UInt32 {
        var c:UInt32=0xffffffff
        for b in bytes { c ^= UInt32(b);for _ in 0..<8 { c=(c>>1)^((c&1)==1 ? 0xedb88320:0) } }
        return c^0xffffffff
    }
    static func chunk(_ type:String,_ data:[UInt8])->[UInt8] {
        let payload=Array(type.utf8)+data
        return be(UInt32(data.count))+payload+be(crc(payload))
    }
    static func encode(size:Int,scanlines:[UInt8])->[UInt8] {
        var z:[UInt8]=[0x78,0x01]
        var offset=0
        while offset<scanlines.count {
            let count=min(65535,scanlines.count-offset)
            let n=UInt16(count), inv = ~n
            z += [offset+count==scanlines.count ? 1:0,UInt8(truncatingIfNeeded:n),UInt8(n>>8),
                  UInt8(truncatingIfNeeded:inv),UInt8(inv>>8)]
            z += scanlines[offset..<offset+count];offset += count
        }
        var a:UInt32=1,b:UInt32=0
        for x in scanlines { a=(a+UInt32(x))%65521;b=(b+a)%65521 }
        z += be((b<<16)|a)
        var png:[UInt8]=[137,80,78,71,13,10,26,10]
        png += chunk("IHDR",be(UInt32(size))+be(UInt32(size))+[8,6,0,0,0])
        png += chunk("IDAT",z)
        png += chunk("IEND",[])
        return png
    }
}
