test("Task 1: Middle", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Middle: 5"), true);
});

test("Task 2: Compartments", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Compartments: 3"), true);
});
