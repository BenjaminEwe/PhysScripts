# PhysScripts

This is a project to create a set of Python scripts to solve problems in physics. The scripts are based generally on the contents of OpenStax University Physics volumes 1 and 2. The concrete problems to support come from the files in `InputProblems/` — the exam PDFs in `InputProblems/ProblemSets/` are examples of the kinds of problems we want to be able to solve, not the full scope. The full list of chapters to support is tracked in `InputProblems/Curriculum.md`.

There are 2 main tasks: **test creation** and **implementation**. They are separate phases: a given run will be asked to do one or the other.

# Task: Test creation

We will be using test-driven development. For the relevant problems (see `InputProblems/Curriculum.md`), evaluate:

1. Is this something a script could help solve? A question like "Given v_x=foo and theta=bar, find the distance of..." can easily be helped with a script, but a question like "Is centripetal force a real or fictitious force" is less likely to be relevant.
2. Write Gherkin-style tests for the expected functionality. Feel free to borrow very directly from the supplied problems.
3. Note down in `InputProblems/NotRelevant.md` any problems you don't find relevant for scripting, along with a short explanation of your reasoning.
4. Create an issue for the feature, commit the tests on a branch, and submit a pull request.

The implementation phase later uses these issues to find what to implement, so make each issue describe the functionality (inputs, units, expected behaviour) clearly.

# Task: Implementation

1. Pick an open issue created by the test-creation phase and implement the functionality it describes.
2. Check all tests succeed.
3. Write Zensical documentation for the functionality. See `ZensicalGuidelines.md`.
4. Evaluate if these are the final scripts needed for a chapter. If so, move that chapter from To Do into Done in `InputProblems/Curriculum.md`.
5. Create a commit closing the issue and submit a pull request.

See `Implementation.md` for general implementation rules.

# Programming Generally

* Try to make all user inputs require units too. Maybe consider using the Pint package or something else?
* Do not reinvent the wheel. If another package already implements some or all functionality needed, just import that and give it a nice wrapper or make it available through the package.
* For any problems where you need to do visual output, seriously consider using a library like matplotlib, networkX, etc. This package does *not* need terminal support; it will be used entirely within Jupyter Notebooks.

# General

* If you hit a wall or find a problem, like some command not working due to a lacking program or such, please either:
  1. Fix the problem (though you do not have sudo)
  2. Ask me to fix it: I do have sudo
  3. Note down the limitation so future runs don't hit the same problem. You may use `AgentNotes.md` for this (or any other) purpose.
* If something is unclear, just ask me. Don't worry about the small stuff, you may make executive decisions there.
