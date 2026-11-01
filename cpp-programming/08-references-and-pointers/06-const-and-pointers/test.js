test("Task 1: Viewed", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Viewed: 10"), true);
});

test("Task 2: Linked", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Linked: 9"), true);
});
