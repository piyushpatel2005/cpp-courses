test("Task 1: Add a read-only loop to", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Available: 2"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty available: 0"), true);
});

test("Task 2: Add a read-only loop to", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Pages: 540"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty pages: 0"), true);
});
