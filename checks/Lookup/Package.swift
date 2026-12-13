// swift-tools-version: 6.0
import PackageDescription

let package = Package(
  name: "Lookup",
  platforms: [.macOS(.v13)],
  products: [.library(name: "Lookup", targets: ["Lookup"])],
  targets: [
    .target(name: "Lookup"),
    .testTarget(name: "LookupTests", dependencies: ["Lookup"]),
  ]
)
