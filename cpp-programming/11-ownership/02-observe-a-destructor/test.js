test("Task 1: Make `~Session()` print `Session closed` followed by a newline", () => {
  assert.equal(OUTPUT.trim(), "Working\nSession closed\nAfter block");
});
