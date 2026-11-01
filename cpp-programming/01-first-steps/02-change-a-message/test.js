test("Task 1: Community room open", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Community room open").length, 1);
});
