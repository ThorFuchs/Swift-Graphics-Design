// swift-tools-version: 6.4
import PackageDescription

let package = Package(
    name: "Swift-Graphics-Design",
    platforms: [.macOS(.v15), .iOS(.v18)],
    products: [
        .library(name: "GraphicsDesign", targets: ["GraphicsDesign"]),
        .library(name: "GraphicsDesignSVG", targets: ["GraphicsDesignSVG"]),
        .library(name: "GraphicsDesignApple", targets: ["GraphicsDesignApple"]),
        .executable(name: "graphics-design-atlas", targets: ["GraphicsDesignAtlas"])
    ],
    targets: [
        .target(name: "GraphicsDesign", resources: [.copy("Resources")]),
        .target(name: "GraphicsDesignSVG", dependencies: ["GraphicsDesign"]),
        .target(name: "GraphicsDesignApple", dependencies: ["GraphicsDesign"]),
        .executableTarget(name: "GraphicsDesignAtlas", dependencies: ["GraphicsDesign","GraphicsDesignSVG"]),
        .testTarget(name: "GraphicsDesignTests", dependencies: ["GraphicsDesign","GraphicsDesignSVG","GraphicsDesignApple"])
    ]
)
