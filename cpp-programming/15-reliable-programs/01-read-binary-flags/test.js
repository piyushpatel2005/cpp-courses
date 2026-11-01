test("Task 1: Set", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Borrow: true"), true);
});

test("Task 2: Set", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Edit: false"), true);
});
