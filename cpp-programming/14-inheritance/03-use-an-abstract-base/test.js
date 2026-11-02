test("Task 1: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Daily cents: 75"), true);
});

test("Task 2: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Free cents: 0"), true);
});
