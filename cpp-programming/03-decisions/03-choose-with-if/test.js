test("Task 1: Bring more chairs", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Bring more chairs").length, 1);
});
