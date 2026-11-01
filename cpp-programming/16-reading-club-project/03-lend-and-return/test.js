test("Task 1: Complete the successful path of", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Lending: true false false | on loan: true"), true);
});

test("Task 2: Complete the successful path of", () => {
    assert.equal(OUTPUT.trim().split(/\r?\n/).includes("Returning: true false false | on loan: false"), true);
});
