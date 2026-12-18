1. Giving no answer is better than giving a wrong answer. Fail hard on invalid or physically unsolvable input rather than guessing. However, when a case cannot by its nature have a single answer, still provide helpful functionality:
   - Example 1: A function expects to give one numerical answer to a problem, but an edge-case input actually creates multiple answers: Consider returning a list of answers.
   - Example 2: A function expects to give one numerical answer to a problem, but an edge-case input actually creates infinitely many answers: Consider creating a function that allows checking *a* solution against the problem to see if it is *a* valid solution.
2. No internet should be used for running the package after it has been downloaded. If needed, make local json files containing necessary data.
3. Keep functionality spread across multiple files that are used for the package.
4. No legacy support: Neither for old systems nor for prior implementations. No-one is relying on our API, so make breaking changes freely, just make sure the tests pass.
5. You may rely on problems being multiple-choice questions, and thus ask for the set of potential answers if needed. Do note the correct answer to a question may be "None of the above", in which case the correct answer will of course not be in the list.
