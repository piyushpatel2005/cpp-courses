test("Task 1: Make", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Statuses: available on loan"), true);
});

test("Task 2: Use the stream in", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("101 | River Paths | 180 pages | available"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("102 | City Gardens | 240 pages | on loan"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("103 | Night Sky | 120 pages | available"), true);
});

test("Task 3: Use the stream in", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Summary: 3 books | 2 available | 540 pages"), true);
});
