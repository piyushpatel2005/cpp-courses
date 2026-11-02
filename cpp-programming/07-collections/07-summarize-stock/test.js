test("Task 1: Stock units", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Stock units: 14"), true);
});

test("Task 2: Low bins", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Low bins: 2"), true);
});
