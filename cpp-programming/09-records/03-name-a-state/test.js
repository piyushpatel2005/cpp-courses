test("Task 1: Ready label", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Ready label: In stock"), true);
});

test("Task 2: Order label", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Order label: On order"), true);
});
