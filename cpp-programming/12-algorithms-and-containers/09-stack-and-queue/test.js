test("Task 1: Call `pop()` on the nonempty `undo` stack to remove its newest item", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Undo next: 3"), true, "Expected complete line: Undo next: 3");
});

test("Task 2: Call `pop()` on the nonempty `waiting` queue to remove its oldest item", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Waiting next: 7"), true, "Expected complete line: Waiting next: 7");
});
