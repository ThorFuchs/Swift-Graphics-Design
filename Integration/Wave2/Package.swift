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
        .package(url: "https://github.com/ThorFuchs/Swift-Fonts.git", revision: "8411d3c42b4a4a24a0cdb879efcce0281dc8e20c"),
        .package(url: "https://github.com/ThorFuchs/Swift-Typography.git", revision: "d163a6e1fe806a431aaa76297139e87ee5729997"),
        .package(url: "https://github.com/ThorFuchs/Swift-Color.git", exact: "0.1.1"),
        .package(url: "https://github.com/ThorFuchs/Swift-DesignTokens.git", revision: "4954e2b57a21360fd45c06bb8536d7062b1539aa"),
        .package(url: "https://github.com/ThorFuchs/Swift-DiagramKit.git", exact: "0.3.1"),
        .package(url: "https://github.com/ThorFuchs/Swift-Typography-Graphics.git", revision: "9e182a50348f233681c84e623150de8c5fbaa98d"),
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
