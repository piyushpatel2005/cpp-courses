test("Task 1: Selected units", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Selected units: 12"), true);
});

test("Task 2: Reserve", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Reserve: 9"), true);
});
