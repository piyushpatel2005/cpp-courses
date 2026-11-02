test("Task 1: Repair the loop condition so only positive entries contribute. Expect", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Mixed: 13"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("No positives: 0"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Empty: 0"), true);
});
