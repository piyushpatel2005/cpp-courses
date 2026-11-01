test("Task 1: Community workshop", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Community workshop").length, 1);
});

test("Task 2: Places: 24", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Places: 24").length, 1);
});
