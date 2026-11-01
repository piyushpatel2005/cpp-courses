test("Task 1: Bundles: 4", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Bundles: 4").length, 1);
});

test("Task 2: Loose tags: 5", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Loose tags: 5").length, 1);
});
