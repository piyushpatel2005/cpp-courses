test("Task 1: Session: Craft table", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Session: Craft table").length, 1);
});
