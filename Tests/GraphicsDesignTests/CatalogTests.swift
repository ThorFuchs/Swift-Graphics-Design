// SPDX-License-Identifier: Apache-2.0
import Foundation
import Testing
@testable import GraphicsDesign

@Test func bundledCatalog() throws {
    let c = try DesignCatalog.bundled()
    #expect(try c.namedColor("SteelBlue").hexRGB == "#4682B4")
    #expect(try c.namedColor("transparent").alpha == 0)
    #expect(try c.color("color.ramp.blue.base") == c.color("color.ramp.blue.500"))
    #expect(try c.dimension("dimension.font.m").value == 16)
    #expect(try c.typography("typography.label").fontFamily == "Source Sans 3")
    #expect(try c.font(role: "editorial").family == "Noto Serif")
    #expect(try c.font(role: "code").family == "Cascadia Mono")
    #expect(try c.font(alias: "serif.classical") == c.font(family: "EB Garamond"))
    #expect(try c.palette("categorical.editorial", count: 2).count == 2)
    #expect(throws: DesignError.paletteOverflow("categorical.editorial")) { try c.palette("categorical.editorial", count: 100) }
    #expect(throws: DesignError.typeMismatch("dimension.font.m")) { try c.color("dimension.font.m") }
    #expect(throws: DesignError.unknownFont("serif")) { try c.font(alias: "serif") }
}

@Test func malformedColors() throws {
    #expect(throws: DesignError.invalidToken("sRGB")) { try SRGBColor(red: 2, green: 0, blue: 0) }
    let bad = Data(#"{"colorSpace":"srgb","components":[0,0],"alpha":1}"#.utf8)
    #expect(throws: DesignError.invalidToken("sRGB")) { try JSONDecoder().decode(SRGBColor.self, from: bad) }
}

@Test func cycleRejected() throws {
    let t = Data(#"{"a":{"$type":"color","$value":"{b}"},"b":{"$type":"color","$value":"{a}"}}"#.utf8)
    let c = try DesignCatalog(tokenData: t, fontData: Data(#"{"families":[],"defaultRoles":{}}"#.utf8), paletteData: Data(#"{"palettes":{}}"#.utf8))
    #expect(throws: DesignError.aliasCycle("a")) { try c.color("a") }
}

/// CT-X01 unit contract at this repository's layer: a typography size stays a CSS px
/// value with its unit attached. GraphicsDesign performs no point conversion and has no
/// DiagramKit style adapter, so nothing here can convert twice or drop the unit.
@Test func typographySizeKeepsItsCSSPixelUnit() throws {
    let c = try DesignCatalog.bundled()
    #expect(try c.typography("typography.body").fontSize == DesignDimension(value: 16, unit: "px"))
    #expect(try c.typography("typography.label").fontSize == DesignDimension(value: 14, unit: "px"))
    // A size in any other unit is refused rather than read as px (or as points).
    for unit in ["pt", "rem", ""] {
        let t = Data(#"{"s":{"$type":"dimension","$value":{"value":12,"unit":"\#(unit)"}},"t":{"$type":"typography","$value":{"fontFamily":"Source Sans 3","fontSize":"{s}","fontWeight":400,"letterSpacing":{"value":0,"unit":"px"},"lineHeight":1.25}}}"#.utf8)
        let d = try DesignCatalog(tokenData: t, fontData: Data(#"{"families":[],"defaultRoles":{}}"#.utf8), paletteData: Data(#"{"palettes":{}}"#.utf8))
        #expect(throws: DesignError.invalidToken("s")) { try d.dimension("s") }
        #expect(throws: DesignError.invalidToken("t")) { try d.typography("t") }
    }
}
