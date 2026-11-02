test("Task 1: Child", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Age 12: Child"), true);
});

test("Task 2: Teen", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Age 13: Teen"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Age 14: Teen"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Age 15: Teen"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Age 16: Teen"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Age 17: Teen"), true);
});

test("Task 3: Adult", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Age 18: Adult"), true);
});
