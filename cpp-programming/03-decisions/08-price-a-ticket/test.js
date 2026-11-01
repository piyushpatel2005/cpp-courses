test("Task 1: Base cents: 600", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Base cents: 600").length, 1);
});

test("Task 2: Discount cents: 100", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Discount cents: 100").length, 1);
});

test("Task 3: Ticket: $5.00", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Ticket: $5.00").length, 1);
});
