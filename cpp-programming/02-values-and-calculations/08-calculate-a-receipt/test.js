test("Task 1: Subtotal: $8.25", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Subtotal: $8.25").length, 1);
});

test("Task 2: Amount due: $9.50", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Amount due: $9.50").length, 1);
});
