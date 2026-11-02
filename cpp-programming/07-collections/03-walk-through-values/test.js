test("Task 1: Units", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Units: 22"), true);
});

test("Task 2: Large bins", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Large bins: 2"), true);
});
