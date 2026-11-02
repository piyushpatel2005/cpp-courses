test("Task 1: Book swap", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Book swap").length, 1);
});

test("Task 2: Room 4", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Room 4").length, 1);
});
