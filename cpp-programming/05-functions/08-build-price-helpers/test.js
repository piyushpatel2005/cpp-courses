test("Task 1: Make itemsCents return the quantity multiplied by the unit price", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Items: 1300").length, 1);
});

test("Task 2: Implement the delivery rule in deliveryCents: return 0 at or above 2000 cents, otherwise 150", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Delivery small: 150").length, 1);
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Delivery boundary: 0").length, 1);
});
