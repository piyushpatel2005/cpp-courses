test("Task 1: First", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("First: 6"), true);
});

test("Task 2: Raw total", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Raw total: 15"), true);
});
