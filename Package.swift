// swift-tools-version: 6.2
import PackageDescription

let package = Package(
    name: "Swift-Graphics-Design",
    products: [.library(name: "GraphicsDesign", targets: ["GraphicsDesign"])],
    targets: [
        .target(name: "GraphicsDesign", resources: [.copy("Resources")]),
        .testTarget(name: "GraphicsDesignTests", dependencies: ["GraphicsDesign"])
    ]
)
