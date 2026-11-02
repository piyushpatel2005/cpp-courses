test("Task 1: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("First: Collect at desk"), true);
});

test("Task 2: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Second: Deliver to door"), true);
});
