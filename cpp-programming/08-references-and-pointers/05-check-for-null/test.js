test("Task 1: Missing", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Missing: -1"), true);
});

test("Task 2: Present", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Present: 8"), true);
});
