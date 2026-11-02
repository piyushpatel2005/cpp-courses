test("Task 1: Initialize `reserved` using `std::make_unique<int>(32)`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Reserved: 32"), true, "Expected complete line: Reserved: 32");
});
