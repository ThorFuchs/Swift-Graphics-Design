// swift-tools-version: 6.4
import PackageDescription

let package = Package(
    name: "Swift-Graphics-Design",
    platforms: [.macOS(.v15), .iOS(.v18)],
    products: [.library(name: "GraphicsDesign", targets: ["GraphicsDesign"])],
    targets: [
        .target(name: "GraphicsDesign", resources: [.copy("Resources")]),
        .testTarget(name: "GraphicsDesignTests", dependencies: ["GraphicsDesign"])
    ]
)
