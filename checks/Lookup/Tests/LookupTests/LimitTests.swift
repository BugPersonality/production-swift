import Lookup
import Testing

@Test func exactLimit() {
  #expect(admits(count: 2, limit: 2))
  #expect(admits(count: .min, limit: .min))
}

@Test func belowLimit() {
  #expect(admits(count: 3, limit: 4))
  #expect(admits(count: -1, limit: 0))
}

#if canImport(XCTest)
  import XCTest
  final class LimitTests: XCTestCase {
    func testOverLimit() {
      XCTAssertFalse(admits(count: 3, limit: 2))
    }
  }
#else
  @Test func overLimit() {
    #expect(!admits(count: 3, limit: 2))
  }
#endif
