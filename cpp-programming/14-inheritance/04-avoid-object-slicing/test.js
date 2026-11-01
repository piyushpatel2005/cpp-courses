test("Task 1: Change", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Inspected: family"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Original: family"), true);
});
