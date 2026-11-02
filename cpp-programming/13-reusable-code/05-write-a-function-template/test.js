test("Task 1: Complete", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Integer: 9"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Decimal: 2.5"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Reversed integer: 9"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Reversed decimal: 2.5"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Equal: 4"), true);
});
