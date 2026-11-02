test("Task 1: Initialize", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Repeatable: true"), true);
});

test("Task 2: Give", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("In range: true"), true);
});
