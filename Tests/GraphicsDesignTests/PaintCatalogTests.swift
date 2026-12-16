// SPDX-License-Identifier: Apache-2.0
import Foundation
import Testing
@testable import GraphicsDesign

@Test func fullPaintInventory() throws {
    let c = try PaintCatalog.bundled()
    #expect(c.tilePresets.count == 58)
    #expect(Set(c.tilePresets.map(\.family)).count == 14)
    #expect(c.accessibilityCandidates.count == 8)
    #expect(c.gradientIDs.count == 12)
    #expect(c.meshIDs.count == 4)
    for t in c.tilePresets {
        #expect(try c.tile(t.id) == c.tile(t.key))
        #expect(!t.operations.isEmpty)
    }
    for id in c.gradientIDs {
        let g = try c.gradient(id)
        #expect(try g.sample(at: 0) == g.stops.first?.color)
        #expect(try g.sample(at: 1) == g.stops.last?.color)
        for s in g.stops { #expect(try g.sample(at: s.position) == s.color) }
    }
    for id in c.meshIDs {
        let m = try c.mesh(id)
        #expect(m.grid.points.count == 9)
        #expect(m.grid.colors.count == 9)
        #expect(m.grid.interpolationProfile == "renderer-profile-pending")
    }
    for id in DrawingStyleID.allCases { _ = try c.drawingStyle(id) }
}

private let ink = "color.semantic.ink"
private let paper = "color.semantic.paper"

@Test func tileIdentityAndBinding() throws {
    let c = try PaintCatalog.bundled()
    let t = try c.tile("TIL-0002")
    #expect(t.key == "dots.bold")
    #expect(t.operations == [TileOperation(channel: .primary,
                                          primitive: .circle(center: .init(x: 0.5, y: 0.5), radius: 0.18))])
    let a = try c.resolve(tile: .init(preset: t.id, channels: [paper, ink, ink, ink],
                                    cellPx: .init(width: 16, height: 20),
                                    phaseCycles: .init(x: -0.75, y: 2.5), rotationDegrees: -90))
    let b = try c.resolve(tile: .init(preset: t.key, channels: [paper, ink, ink, ink],
                                    cellPx: .init(width: 16, height: 20),
                                    phaseCycles: .init(x: 0.25, y: 0.5), rotationDegrees: 270))
    #expect(a == b)
    #expect(a.phaseCycles == .init(x: 0.25, y: 0.5))
    #expect(a.color(for: .background).hexRGB == "#FFFFFF")
    #expect(throws: PaintError.unknownPreset("tile", "Bold dots")) { try c.tile("Bold dots") }
}

@Test func invalidPaintBindings() throws {
    let c = try PaintCatalog.bundled()
    for size in [PaintSize(width: 0, height: 1), .init(width: .infinity, height: 2),
                 .init(width: 4097, height: 1), .init(width: .nan, height: 2)] {
        #expect(throws: PaintError.invalidBinding("tile geometry")) {
            try c.resolve(tile: .init(preset: "TIL-0001", channels: [paper, ink, ink, ink], cellPx: size))
        }
    }
    #expect(throws: PaintError.invalidBinding("tile opacity")) {
        try c.resolve(tile: .init(preset: "TIL-0001", channels: ["color.named.transparent",ink,ink,ink],
                                  cellPx: .init(width: 12, height: 12)))
    }
    #expect(throws: PaintError.invalidBinding("tile geometry")) {
        try c.resolve(tile: .init(preset: "TIL-0001", channels: [paper], cellPx: .init(width: 12, height: 12)))
    }
    #expect(throws: DesignError.unknownToken("color.named.invalid")) {
        try c.resolve(.init(paint: .solid(color: "color.named.invalid")))
    }
    #expect(throws: DesignError.typeMismatch("dimension.font.m")) {
        try c.resolve(.init(paint: .solid(color: "dimension.font.m")))
    }
    #expect(throws: PaintError.unknownPreset("mesh", "missing")) { try c.mesh("missing") }
    #expect(throws: PaintError.invalidBinding("opacity")) {
        try c.resolve(.init(paint: .solid(color: paper), opacity: .nan))
    }
}

@Test func analyticRampSampling() throws {
    let black = try SRGBColor(red: 0, green: 0, blue: 0)
    let white = try SRGBColor(red: 1, green: 1, blue: 1)
    let transparentRed = try SRGBColor(red: 1, green: 0, blue: 0, alpha: 0)
    let blue = try SRGBColor(red: 0, green: 0, blue: 1)
    let g = GradientPreset(id: "fixture", tokenPath: "gradient.fixture", stops: [
        .init(position: 0, color: transparentRed), .init(position: 0.5, color: blue),
        .init(position: 0.5, color: white), .init(position: 1, color: black)
    ], geometry: .linear(start: .init(x: 0, y: 0), end: .init(x: 1, y: 0)),
       spread: .pad, interpolation: .premultipliedEncodedSRGB)
    let quarter = try g.sample(at: 0.25)
    #expect(quarter.components == [0,0,1])
    #expect(quarter.alpha == 0.5)
    #expect(try g.sample(at: 0.5) == white)
    #expect(try g.sample(at: 0.75).components == [0.5,0.5,0.5])
    #expect(throws: PaintError.invalidSamplePosition) { try g.sample(at: .nan) }
    #expect(throws: PaintError.invalidSamplePosition) { try g.sample(at: -0.01) }
}

@Test func meshReplayAndRejects() throws {
    let c = try PaintCatalog.bundled()
    let expected = try c.mesh("seeded-studio").grid
    let recipe = try #require(expected.generation)
    let replay = try c.seededMesh(seed: recipe.seed, palette: recipe.palette, centerJitter: recipe.centerJitter)
    #expect(replay == expected)
    #expect(replay.points[4] == .init(x: 0.421768034, y: 0.439157625))
    #expect(try c.seededMesh(seed: 1730, palette: recipe.palette) != replay)
    #expect(throws: PaintError.invalidBinding("mesh recipe")) { try c.seededMesh(seed: 0, palette: [ink]) }
    #expect(throws: PaintError.invalidBinding("mesh recipe")) { try c.seededMesh(seed: 1, palette: []) }
    #expect(throws: PaintError.invalidBinding("mesh recipe")) {
        try c.seededMesh(seed: 1, palette: [ink], centerJitter: 0.21)
    }
    #expect(throws: DesignError.unknownToken("color.named.invalid")) {
        try c.seededMesh(seed: 1, palette: [ink,"color.named.invalid"])
    }
}

@Test func selectorResolutionAndStyle() throws {
    let c = try PaintCatalog.bundled()
    let json = Data(#"{"paint":{"kind":"tile","preset":"TIL-0007","channels":["color.named.white","color.semantic.ink","color.semantic.ink","color.semantic.ink"],"cellPx":[12,12],"anchorPx":[0,0],"phaseCycles":[0,0],"rotationDegrees":0},"drawingStyle":"precise","fallback":"strict","opacity":0.5}"#.utf8)
    let r = try c.resolve(selectorJSON: json)
    #expect(r.opacity == 0.5)
    #expect(r.fallback == .strict)
    #expect(r.drawingStyle == .precise)
    guard case .tile(let tile) = r.paint else { Issue.record("wrong paint"); return }
    #expect(tile.channels.allSatisfy { $0.alpha == 1 })
    let mesh = try c.resolve(selectorJSON: Data(#"{"paint":{"kind":"mesh","preset":"seeded-studio"},"drawingStyle":"sketch-notebook","fallback":"allowBoundedRasterPaint","opacity":1}"#.utf8))
    #expect(mesh.fallback == .allowBoundedRasterPaint)
    guard case .sketch(let style) = mesh.drawingStyle else { Issue.record("wrong style"); return }
    #expect(style.seed == 1729 && style.preserveVertices && style.fillStyle == .hachure)
}

@Test func selectorRejects() throws {
    let c = try PaintCatalog.bundled()
    for s in [
        #"{"paint":{"kind":"solid","color":"color.named.white","preset":"ocean"},"drawingStyle":"precise","fallback":"strict","opacity":1}"#,
        #"{"paint":{"kind":"solid","color":"color.named.white"},"drawingStyle":"precise","fallback":"strict","opacity":1,"extra":true}"#,
        #"{"paint":{"kind":"gradient","preset":"ocean"},"drawingStyle":"random","fallback":"strict","opacity":1}"#,
        #"{"paint":{"kind":"solid","color":"dimension.font.m"},"drawingStyle":"precise","fallback":"strict","opacity":1}"#,
        #"{"paint":{"kind":"solid","color":"color.named.white"},"drawingStyle":"precise","fallback":"strict"}"#,
        #"{"paint":{"kind":"tile","preset":"TIL-0007","channels":["color.named.white","color.semantic.ink","color.semantic.ink","color.semantic.ink"],"cellPx":[12],"anchorPx":[0,0],"phaseCycles":[0,0],"rotationDegrees":0},"drawingStyle":"precise","fallback":"strict","opacity":1}"#
    ] {
        #expect(throws: PaintError.self) { try c.resolve(selectorJSON: Data(s.utf8)) }
    }
    #expect(throws: PaintError.invalidSelector("size")) {
        try c.resolve(selectorJSON: Data(repeating: 0, count: 16_385))
    }
    #expect(throws: PaintError.unknownPreset("gradient", "missing")) {
        try c.resolve(selectorJSON: Data(#"{"paint":{"kind":"gradient","preset":"missing"},"drawingStyle":"precise","fallback":"strict","opacity":1}"#.utf8))
    }
}
