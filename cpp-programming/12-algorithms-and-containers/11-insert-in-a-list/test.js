test("Task 1: Inside the supplied guard, insert `\"Cook\"` before `position`", () => {
  assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Steps: Prepare Cook Serve"), true, "Expected complete line: Steps: Prepare Cook Serve");
});
