test("Task 1: Implement", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Combined: 200"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Originals: 120 80"), true);
});
