test("Task 1: Empty total", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty total: 0"), true);
});

test("Task 2: Stock total", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Stock total: 15"), true);
});
