test("Task 1: Corrected", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Corrected: 11"), true);
});

test("Task 2: Remaining", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Remaining: 2"), true);
});
