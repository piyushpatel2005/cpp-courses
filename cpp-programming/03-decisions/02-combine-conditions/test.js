test("Task 1: Ready: true", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Ready: true").length, 1);
});

test("Task 2: Eligible: true", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Eligible: true").length, 1);
});

test("Task 3: Needs registration: false", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Needs registration: false").length, 1);
});
