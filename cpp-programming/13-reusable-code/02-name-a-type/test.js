test("Task 1: Return a", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Count: 3"), true);
});

test("Task 2: Complete", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("First: Harbor"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty first: none"), true);
});
