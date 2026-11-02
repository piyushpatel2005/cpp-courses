test("Task 1: Pens", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Pens: 9"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Pads: 8"), true);
});
