test("Task 1: Use", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Magazine issue: 7"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Ordinary issue: 0"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Missing issue: 0"), true);
});
