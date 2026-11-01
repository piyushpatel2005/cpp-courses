test("Task 1: Replace the first placeholder with the complete River Paths record from the table. Expect", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Record 1: 101 | River Paths | 180 | false"), true);
});

test("Task 2: Replace the second placeholder with the complete City Gardens record. Expect", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Record 2: 102 | City Gardens | 240 | true"), true);
});

test("Task 3: Replace the third placeholder with the complete Night Sky record. Expect", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Record 3: 103 | Night Sky | 120 | false"), true);
});
