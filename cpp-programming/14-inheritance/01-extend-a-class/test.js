test("Task 1: Forward", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Member: Mina"), true);
});

test("Task 2: Initialize the derived member", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Shift: 2"), true);
});
