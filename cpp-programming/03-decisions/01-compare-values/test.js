test("Task 1: Has space: true", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Has space: true").length, 1);
});

test("Task 2: Full: false", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Full: false").length, 1);
});
