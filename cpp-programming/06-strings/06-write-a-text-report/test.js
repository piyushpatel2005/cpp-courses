test("Task 1: Replace false with std::getline(source, title) to read and check the full title", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Book: The Quiet Orchard").length, 1);
});

test("Task 2: Make memberLabel return its two parameters joined with one space", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Member: Lena Ortiz").length, 1);
});
