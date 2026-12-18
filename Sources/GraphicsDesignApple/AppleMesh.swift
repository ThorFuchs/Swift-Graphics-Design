// SPDX-License-Identifier: Apache-2.0
import GraphicsDesign
#if canImport(SwiftUI)
import SwiftUI

/// Native Apple adapter, not a portable mesh-interpolation guarantee.
@available(macOS 15, iOS 18, *)
public enum AppleMesh {
    public static func gradient(_ grid:MeshGrid)->MeshGradient {
        func color(_ c:SRGBColor)->Color {
            Color(.sRGB,red:c.components[0],green:c.components[1],blue:c.components[2],opacity:c.alpha)
        }
        return MeshGradient(width:grid.width,height:grid.height,
                            points:grid.points.map{SIMD2<Float>(Float($0.x),Float($0.y))},
                            colors:grid.colors.map(color),background:color(grid.background),
                            smoothsColors:grid.smoothsColors,colorSpace:.device)
    }
}
#endif
