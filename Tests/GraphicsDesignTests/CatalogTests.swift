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
