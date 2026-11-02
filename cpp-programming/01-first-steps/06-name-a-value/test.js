test("Task 1: Chairs: 18", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Chairs: 18").length, 1);
});
