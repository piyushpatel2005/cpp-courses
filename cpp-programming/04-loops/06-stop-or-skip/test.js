test("Task 1: In the first loop, use break when entry == 4, before updating accepted", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Accepted: 3").length, 1);
});

test("Task 2: In the second loop, use continue when seat == 3, before updating available", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Available: 4").length, 1);
});
