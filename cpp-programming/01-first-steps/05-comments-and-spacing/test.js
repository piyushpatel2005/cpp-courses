test("Task 1: Collect name tags", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Collect name tags").length, 1);
});
