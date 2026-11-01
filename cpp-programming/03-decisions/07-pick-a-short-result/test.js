test("Task 1: Go to: Registration desk", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).filter(line => line === "Go to: Registration desk").length, 1);
});
