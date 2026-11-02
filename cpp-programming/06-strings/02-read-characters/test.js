test("Task 1: Initialize first from index 0 of code", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "First: B").length, 1);
});

test("Task 2: Use a std::size_t index loop from 0 while index < code.size() to print each character after the supplied Walk:  label", () => {
  assert.equal(OUTPUT.split(/\r?\n/).filter(line => line === "Walk: BOOK").length, 1);
});
