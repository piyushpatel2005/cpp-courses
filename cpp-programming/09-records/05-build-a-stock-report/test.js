test("Task 1: Ready units", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Ready units: 13"), true);
});

test("Task 2: Ordered items", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Ordered items: 1"), true);
});
