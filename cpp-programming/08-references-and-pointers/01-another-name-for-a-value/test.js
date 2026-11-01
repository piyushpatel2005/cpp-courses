test("Task 1: Units after restock", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Units after restock: 13"), true);
});
