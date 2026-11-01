test("Task 1: Arrivals", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Arrivals: 2 Folders 6"), true);
});

test("Task 2: Catalog units", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Catalog units: 14"), true);
});
