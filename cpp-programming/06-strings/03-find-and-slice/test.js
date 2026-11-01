test("Task 1: Initialize separator using record.find(':')", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Separator: 4").length, 1);
});

test("Task 2: Make afterSeparator return the substring beginning one position after its valid position parameter", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Name: Garden").length, 1);
});
