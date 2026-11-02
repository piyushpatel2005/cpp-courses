test("Task 1: Places available", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Booked 11: Places available"), true);
});

test("Task 2: Fully booked", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Booked 12: Fully booked"), true);
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Booked 13: Fully booked"), true);
});
