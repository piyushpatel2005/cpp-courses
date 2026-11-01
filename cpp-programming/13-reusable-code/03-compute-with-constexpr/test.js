test("Task 1: Implement", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("First capacity: 12"), true);
});

test("Task 2: Set the", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Second capacity: 20"), true);
});
