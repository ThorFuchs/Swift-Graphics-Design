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
    dependencies: [
        .package(url: "https://github.com/ThorFuchs/Swift-DesignTokens.git", from: "0.2.0"),
        .package(url: "https://github.com/ThorFuchs/Swift-DiagramKit.git", from: "0.2.0"),
    ],
    targets: [
        .target(
            name: "GraphicsDesign",
            dependencies: [
                .product(name: "DesignTokens", package: "Swift-DesignTokens"),
                .product(name: "DiagramKit", package: "Swift-DiagramKit"),
            ],
            resources: [.copy("Resources")]
        ),
        .target(name: "GraphicsDesignSVG", dependencies: ["GraphicsDesign"]),
        .target(name: "GraphicsDesignApple", dependencies: ["GraphicsDesign"]),
        .executableTarget(name: "GraphicsDesignAtlas", dependencies: ["GraphicsDesign","GraphicsDesignSVG"]),
        .testTarget(name: "GraphicsDesignTests", dependencies: ["GraphicsDesign","GraphicsDesignSVG","GraphicsDesignApple"])
    ]
)
