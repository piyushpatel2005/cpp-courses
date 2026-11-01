test("Task 1: Complete the successful path of", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Split: true 6"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Rejected: false 99"), true);
});

test("Task 2: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Status: rejected accepted"), true);
});
