test("Task 1: Selected", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Selected: 6"), true);
});

test("Task 2: Table total", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Table total: 27"), true);
});
