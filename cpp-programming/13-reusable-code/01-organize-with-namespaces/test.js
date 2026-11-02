test("Task 1: Initialize", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Morning: 18"), true);
});

test("Task 2: Initialize", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Evening: 24"), true);
});
