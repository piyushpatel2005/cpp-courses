test("Task 1: Complete", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Small fits: true"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Too large fits: false"), true);
});

test("Task 2: After the supplied guard in", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Added: true 20"), true);
});
