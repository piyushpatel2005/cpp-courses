test("Task 1: Meters per display: 4.5", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Meters per display: 4.5").length, 1);
});
