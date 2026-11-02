test("Task 1: Complete the recursive step as one box plus the result for one fewer link. Expect", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Boxes: 4"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty chain: 0"), true);
});
