test("Task 1: Implement", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Found id: 102"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Missing id: true"), true);
});

test("Task 2: Complete", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Label: River Paths"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Missing label: missing"), true);
});
