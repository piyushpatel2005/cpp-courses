test("Task 1: Guests: 14", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Guests: 14").length, 1);
});

test("Task 2: Hours: 2.5", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Hours: 2.5").length, 1);
});

test("Task 3: Room: Oak Hall", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Room: Oak Hall").length, 1);
});
