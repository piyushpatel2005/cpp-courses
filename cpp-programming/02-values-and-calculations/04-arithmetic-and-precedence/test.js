test("Task 1: Cups: 22", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Cups: 22").length, 1);
});

test("Task 2: Chairs: 14", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Chairs: 14").length, 1);
});
