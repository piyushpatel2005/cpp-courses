test("Task 1: Initialize", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Side: 9"), true);
});

test("Task 2: Initialize", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Magnitude: 4.5"), true);
});

test("Task 3: Initialize", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Rounded: 7"), true);
});
