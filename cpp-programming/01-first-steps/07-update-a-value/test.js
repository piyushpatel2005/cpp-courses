test("Task 1: Available chairs: 20", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Available chairs: 20").length, 1);
});
