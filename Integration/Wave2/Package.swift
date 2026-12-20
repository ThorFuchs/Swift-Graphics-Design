// swift-tools-version: 6.0
// SPDX-License-Identifier: Apache-2.0
import PackageDescription

// Wave 2 label witness for Swift-Graphics-Design (issue #27, CT-X01). An isolated
// SwiftPM client: nothing depends on it and it does not change the published
// dependency ranges in ../../Package.swift. Its root revision pins put this
// repository on the shared typography candidate graph, one revision per package
// (root pins override the ranges the packages declare for each other).
// `verify.sh` resolves it fresh and records what SwiftPM actually resolved.
let package = Package(
    name: "GraphicsDesignWave2",
    platforms: [.macOS(.v15), .iOS(.v18)],
    dependencies: [
        .package(name: "Swift-Graphics-Design", path: "../.."),
        .package(url: "https://github.com/ThorFuchs/Swift-Fonts.git", revision: "4173189ef95056d3b37779f17cb385736a3fc991"),
        .package(url: "https://github.com/ThorFuchs/Swift-Typography.git", revision: "119a54f6582539db2d00733ba2d2c924aabbff6d"),
        .package(url: "https://github.com/ThorFuchs/Swift-Color.git", exact: "0.1.1"),
        .package(url: "https://github.com/ThorFuchs/Swift-DesignTokens.git", revision: "219b5643d31b863bd5968ae2c147f9481a11013c"),
        .package(url: "https://github.com/ThorFuchs/Swift-DiagramKit.git", exact: "0.3.1"),
        .package(url: "https://github.com/ThorFuchs/Swift-Typography-Graphics.git", revision: "2eee05517b16dde9ac4d4880b05633c89b6ec886"),
    ],
    targets: [
        .testTarget(name: "Wave2LabelTests", dependencies: [
            .product(name: "GraphicsDesign", package: "Swift-Graphics-Design"),
            .product(name: "Fonts", package: "Swift-Fonts"),
            .product(name: "Typography", package: "Swift-Typography"),
            .product(name: "DesignTokens", package: "Swift-DesignTokens"),
            .product(name: "DiagramKit", package: "Swift-DiagramKit"),
            .product(name: "TypographyGraphics", package: "Swift-Typography-Graphics"),
        ]),
    ],
    swiftLanguageModes: [.v6]
)
