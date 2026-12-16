// SPDX-License-Identifier: Apache-2.0
import Testing
import GraphicsDesign

@Test func fullResourceCensus() throws {
    let c = try DesignCatalog.bundled()
    #expect(c.tokenCount == 414)
    #expect(c.fontCandidates.count == 18)
    #expect(c.fontCandidates.filter { $0.tier == "core" }.count == 6)
    #expect(c.fontCandidates.allSatisfy { $0.admission == "candidate" })
    #expect(c.paletteIDs.count == 10)
    for id in c.paletteIDs {
        let colors = try c.palette(id)
        #expect(!colors.isEmpty)
    }
    let families = ["red","orange","amber","yellow","lime","green","teal","cyan","blue","indigo","violet","magenta","rose","slate","gray"]
    for f in families {
        for step in [50,100,200,300,400,500,600,700,800,900,950] {
            _ = try c.color("color.ramp." + f + "." + String(step))
        }
    }
    for role in ["caption","label","body","title","display","code"] {
        _ = try c.typography("typography." + role)
    }
}
