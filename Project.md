# PhysScripts

This is a project to create a set of Python scripts to solve problems in physics. The scripts are based generally on the contents of OpenStax University Physics volumes 1 and 2. The concrete problems to support come from the files in `InputProblems/` — the exam PDFs in `InputProblems/ProblemSets/` are examples of the kinds of problems we want to be able to solve, not the full scope. The full list of chapters to support is tracked in `InputProblems/Curriculum.md`.

There are 2 main activities, **test creation** and **implementation**. They are done together in a single run per chapter: write the tests first, then go straight into implementation — no separate GitHub issues and no test-only pull requests.

# Workflow (per chapter)

We will be using test-driven development. For the relevant problems (see `InputProblems/Curriculum.md`), do:

**Test creation**

1. Is this something a script could help solve? A question like "Given v_x=foo and theta=bar, find the distance of..." can easily be helped with a script, but a question like "Is centripetal force a real or fictitious force" is less likely to be relevant.
2. Write Gherkin-style tests for the expected functionality. Feel free to borrow very directly from the supplied problems. The tests themselves are the specification of what to implement, so make them state the functionality (inputs, units, expected behaviour) clearly.
3. Note down in `InputProblems/NotRelevant.md` any problems you don't find relevant for scripting, along with a short explanation of your reasoning.

**Implementation** (continues in the same run)

4. Implement the functionality the tests describe. See `Implementation.md` for general implementation rules.
5. Check all tests succeed. CI runs pytest automatically on every pull request (see `.github/workflows/tests.yml`), but still run `.venv/bin/python -m pytest` locally before pushing.
6. Write Zensical documentation for the functionality. See `ZensicalGuidelines.md`.
7. Evaluate if these are the final scripts needed for a chapter. If so, move that chapter from To Do into Done in `InputProblems/Curriculum.md`.
8. Commit everything (tests, implementation, docs) on a branch and submit a single pull request. CI must be green on the PR: pytest on all supported Python versions, plus a strict Zensical build check whenever `docs/` or `zensical.toml` changes.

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
