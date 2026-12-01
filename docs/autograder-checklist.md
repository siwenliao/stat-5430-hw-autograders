# Autograder checklist (hand this to your AI)

Everything below was a *real* bug found while debugging hw6's autograder —
each one passed CI, then broke on real submissions, the real Gradescope run,
or quietly graded nothing. Read [`writing-a-new-autograder.md`](writing-a-new-autograder.md)
first for the happy-path workflow; use this to audit what you built before
opening the PR.

## Before you open the PR

- [ ] **`test_locally.sh` is executable.** `chmod +x` both `R/test_locally.sh`
      and `Python/test_locally.sh`, then confirm with `git diff --summary`
      that the mode change is actually staged. Git tracks the executable bit;
      if it's missing, CI's `lint` job fails fast with a clear message now —
      before this check existed it failed deep in `check-r`/`check-python`
      with a bare `Permission denied` (exit 126) that looked like a CI/infra
      problem rather than a forgotten `chmod`.
- [ ] **No hardcoded personal paths anywhere** — not in `sample_submissions/`,
      not in your own solution key. Search for `setwd(`, `os.chdir(`, and any
      absolute path containing a username or `Desktop`/`Documents`. These
      work on exactly one machine (yours) and nowhere else — not CI, not
      Gradescope, not a classmate's laptop. If a question needs a data file,
      rely on `test_locally.sh` (or the real grading harness) to put it in
      the working directory — don't `chdir` to find it.
- [ ] **`run_autograder`'s placeholder filename is filled in — for real.**
      `TODO_SUBMISSION_NAME` must become the exact filename students submit
      (e.g. `hw6.R`), and it has to match in all three places: `run_autograder`,
      `grade_one_submission.R`, and `test_locally.sh`.
      CI's `lint` job greps `run_autograder` for the literal string
      `TODO_SUBMISSION_NAME` and fails if it's still there, and `check-r`
      actually simulates Gradescope's own directory layout and runs
      `run_autograder` for real — but both of those were added *after* this
      exact bug shipped silently and only showed up on the real Gradescope
      run ("We did not receive any results for this submission" /
      `cp: cannot stat ... No such file or directory`). Still worth checking
      by eye; don't assume CI is the only thing that has to catch it.
- [ ] **The "failing" sample submission is *actually* wrong.** An exact copy
      of the passing sample (or any submission that happens to satisfy every
      check) defeats the CI gate that exists specifically to catch this.
      CI's `lint` job now flags a byte-identical passing/failing pair
      directly, but don't rely on that alone — think about what wrong answer
      you actually want your tests to catch. If you don't have time to write
      a deliberately-subtle wrong answer, an empty file (same filename, no
      content) is an honest, acceptable placeholder — it fails every check
      for a real reason. A *duplicate* of the passing sample is not.
- [ ] **Run `test_locally.sh` against both samples and read the exit code**,
      not just the printed summary — `echo $?` right after, don't pipe
      through something that eats it (e.g. `| tail` silently replaces `$?`
      with `tail`'s own exit code).

## Python (Otter) specific

- [ ] **Test files and the runner must agree on format.** If `tests/*.py`
      files are Otter's `OK_FORMAT` dicts (`test = {...}`), then
      `test_locally.sh` must call `otter generate`/`otter run` — not raw
      `pytest`. Raw `pytest` can't discover an `OK_FORMAT` dict at all; it
      silently reports "0 tests ran" (pytest exit code 5) instead of an
      error, which is easy to miss.
- [ ] **Data files must be passed to `otter generate` explicitly.** Otter's
      grading sandbox only sees the submission and whatever got bundled into
      `autograder.zip` — a CSV sitting in the same directory you ran the
      command from is *not* automatically visible. Pass data files as
      positional args: `otter generate -t tests -r requirements.txt -o
      autograder.zip *.csv`. Same requirement applies when you (the
      instructor) generate the real Gradescope zip later.
- [ ] **Data files live at the autograder root**, next to `otter_config.json`
      and `tests/` — not in a nested `files/` subfolder. Matches every other
      Python homework in the main course repo.
- [ ] **Don't grade a plot by introspecting `plt.gcf()`/axes state after the
      fact.** It's unreliable through Otter's doctest runner even for a
      correct submission (figure state doesn't reliably persist the way you'd
      expect), and no other homework in this course grades plots this way.
      Grade the *data* that feeds the plot (column names, a color/factor
      vector, etc.), and expect students to comment out the actual
      `plt.show()`/plotting call in their submission.

## R (gradeR/testthat) specific

- [ ] **`testthat::test_file()` runs with the working directory set to the
      *test file's own directory*** (e.g. `tests/`), not the submission's.
      Any `read.csv("some_file.csv")` inside a test will silently fail to
      find a file that's sitting right next to the submission. Use
      `read.csv(testthat::test_path("..", "some_file.csv"), ...)` to anchor
      the path to the test file's location regardless of cwd.
- [ ] **`testthat::test_file()` does not make the process exit non-zero on
      test failures by itself.** It just prints a summary and returns. Your
      `test_locally.sh` must explicitly check the results and quit with a
      nonzero status:
      ```r
      results <- testthat::test_file("tests/test_submission.R", reporter = "summary")
      df <- as.data.frame(results)
      if (sum(df$failed) > 0 || sum(df$error) > 0) quit(status = 1)
      ```
      Without this, a submission that fails every single test can still make
      `test_locally.sh` report success — which also means the "failing sample
      must not pass" CI gate is silently not gating anything.
- [ ] **Visibility is a magic string in the test name, not a separate
      field.** Add the literal substring `(visible)` to a `test_that("...")`
      name to show that test's result to students; anything without it is
      hidden by default. (Unlike Otter's explicit `"hidden": True/False`
      key — don't assume the two tools work the same way.)
- [ ] **Don't actually call `plot()`/`hist()` etc. in your solution key** when
      it'll be `source()`-d via `Rscript`/batch mode — it can leave a stray
      `Rplots.pdf` behind that gets accidentally committed. Comment the call
      out, same convention as the Python side; only the inputs to the plot
      (a color vector, factor levels, the data frame's column names) should
      be checked by your tests.
- [ ] **`gradeR::calcGradesForGradescope()` writes to a hardcoded absolute
      path, `/autograder/results/results.json`, by default** (not relative
      to whatever directory you ran it from). If you're simulating
      Gradescope's layout to debug `run_autograder` locally or in CI, you
      need the real `/autograder/{submission,source,results}` directories to
      exist — a stand-in temp directory won't work no matter how you
      rewrite `run_autograder`'s own paths, because the hardcoded path is
      inside the R package itself, not in anything you control. (Pass
      `which_results = "testing"` instead to get a relative `results.json`
      for ad-hoc local debugging.)
- [ ] **Be careful with a second `merge()` on two already-merged tables.**
      If both sides already carry `.x`/`.y` suffixes from a prior merge and
      you call `merge(a, b)` without `by=`/`by.x=`/`by.y=`, R auto-joins on
      *every* shared column name, not just the key you intended — producing
      a silently-wrong join. Always pass explicit merge keys in this
      situation.

## Meta

- [ ] **Verify fixes by running the real tool**, not by reading the code and
      reasoning about what it "should" do. `test_locally.sh` + the actual
      `otter run` / `testthat::test_file()` catches exactly the class of bug
      (working-directory assumptions, format mismatches, exit codes) that's
      invisible from a code read.
