test("Task 1: Item", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Item: Notebooks"), true);
});

test("Task 2: Units", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Units: 14"), true);
});
