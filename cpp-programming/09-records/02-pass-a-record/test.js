test("Task 1: Available", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Available: 1"), true);
});

test("Task 2: Updated units", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Updated units: 7"), true);
});
