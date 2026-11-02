test("Task 1: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Stored: 8"), true);
});

test("Task 2: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Changed: New"), true);
});
