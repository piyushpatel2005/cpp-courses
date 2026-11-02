test("Task 1: Own the derived session and observe cleanup order", () => {
    assert.equal(OUTPUT.trim(), "Begin\nReading cleanup\nBase cleanup\nEnd");
});
