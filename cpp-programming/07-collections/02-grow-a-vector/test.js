test("Task 1: Morning count", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Morning count: 3"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Morning added: 9"), true);
});

test("Task 2: Afternoon total", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Afternoon total: 8 + 4"), true);
});
