test("Task 1: Zone: A", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Zone: A").length, 1);
});

test("Task 2: Open: true", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Open: true").length, 1);
});
