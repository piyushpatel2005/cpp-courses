test("Task 1: Price: $4.50", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Price: $4.50").length, 1);
});
