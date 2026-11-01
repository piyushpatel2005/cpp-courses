test("Task 1: Use", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Granted: 3"), true);
});

test("Task 2: Use", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Restricted: 5"), true);
});
