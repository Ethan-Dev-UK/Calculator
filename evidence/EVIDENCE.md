# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: d6402da
- Reused lab files, tests and examples: 
  - calculator.py was reused, retaining the four original arithmetic functions and the new powers function
  - Supplied batch_runner.py and batch_calculator.py files were incorporated. Supplied CSV files were also used to test the batch processing.
- Feature branch and PR: coursework, https://github.com/Ethan-Dev-UK/Calculator/tree/coursework, evidence/pull-request.pdf
- Self-review: I reviewed the changes made to the repository before merging the Pull Request. 
               I checked that the original calculator functionality had been preserved and that the new batch processing functionality was implemented separately.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1 - Successful calculations. 
                                test_batch_calculator.py
                                test_process_calculation1()
                                Checks process_calculation() correctly performs an arithmetic operation and returns the expected three-value tuple
- Expected result and actual failure: Before implementation, the supplied function was incomplete. The test therefore failed because the function raised NotImplementedError instead of returning the expected result.
                                      The expected behaviour was for process_calculation() to accept an operation and two numerical inputs, perform a calculation and return a tuple containing: status, result and error code.
- Before/fix commits: Before: 35b7c63
                      After: 9a2c647
- Failing/passing local runs: Failing: python3 -m pytest -v
                              Failed because function had not been implemented yet
                              Passing: python3 -m pytest -v
                              Passed after implementation of function
- Failing/passing CI runs: Not completed
- CI diagnosis:
- Cause and implementation fix: Cause of failure was the incomplete implementation of process_calculation().
                                Function was implemented to support addition, subtraction, multiplication and division.
                                Input validation and error handling was also implemented to handle unsupported operations and division by zero.
                                Function now returns a consistent tuple containing the status, calculation result and error code. 

## 3. Repeatable checks and local hook

- Common check script: Script: check.sh, Invocation: ./check.sh
                               Provides a repeatable way of running the automated test suite from the repository root.
                               Same script is used locally and in GitHub Actions to ensure both environments perform the same checks.
- Prerequisites and hook installation: Project requires Python 3.11 and pytest. 
                                       Pre-commit hook is stored in the repositiory under hooks/pre-commit.
                                       Hook runs common check script before allowing a commit. 
- Blocked commit attempt:
- Permitted commit after the fix: git commit -m "Fixed pre-commit issue", fb76ee8. 
                                  When checks are passed, the pre-commit hook allows Git to create the commit
- Hook limitations and independent CI checks: Pre-commit hook provides early feedback by running tests before a commit is created.
                                              This helps prevent code containing unknown failures from entering Git history. 
                                              However, local Git hooks can be bypassed, and are not automatically installed when the repository is cloned.
                                              Therefore, GitHub Actions independently run the automated checks whenever changed are pushed or pulled. 
                                              This ensures that the checks are still performed even if a developer doesn't have the local hook enabled.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: Batch calculator was tested natively using Python before running inside a container. 
                            NORMAL: python3 batch_runner.py data/normal.csv results.csv
                            MIXED: python3 batch_runner.py data/mixed.csv mixed-results.csv
- Container build/run commands and image tag: podman build -t v.1.2.6.
- Input/output transfer: CSV input files are made available to the container so that the batch runner can process them.
                         Batch runner accepts input CSV files and an output CSV file as command line arguments.
- Mixed-run interpretation: Mixed CSV file contains both valid and invalid calculations. Batch runner processes each record independently.
                            When an invalid calculation is encountered the function returns the appropriate error code rather than terminating.
                            All valid calculations are still processed. 
                            Demonstrates that an individual calculation error does not prevent the remaining records from being processed.
- Python version and Docker environment: Python Version 3.12.3, Podman Version 4.9.3
                                         Container image archives can be found: evidence/eam-1.2.6.normal.tar and evidence/eam-1.2.6.mixed.tar

## 5. Container checks in CI during development

Unable to complete in time frame

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: Install the Python dependencies
                                       Run the automated pytest suite
                                       Run the normal and mixed CSV batches
                                       Install and enable the pre-commit hook
                                       Build the container image
                                       Run the batch calculator inside the container
- Outcome and any limitations: A fresh checkout was used to assess whether the project could be reproduced using the instructions provided in the README.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
