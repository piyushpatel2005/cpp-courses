test("Task 1: Capacity: 30", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Capacity: 30").length, 1);
});
