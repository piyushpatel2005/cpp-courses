test("Task 1: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Recorded: 2"), true);
});

test("Task 2: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty total: 0"), true);
});
