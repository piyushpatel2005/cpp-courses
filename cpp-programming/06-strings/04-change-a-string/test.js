test("Task 1: Use indexed assignment to change heading's first character to 'G'", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Heading: Garden club").length, 1);
});

test("Task 2: Use += to append \" confirmed\" to status", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Status: Booking confirmed").length, 1);
});
