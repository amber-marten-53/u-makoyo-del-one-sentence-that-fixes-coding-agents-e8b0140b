# Candidate scoring (judge brief, highest criterion first)

| # | Candidate | On-subject | Paste-ready | Closes loop | Short/memorable | Engineer fix | Total /25 |
|---|---|---|---|---|---|---|---|
| 1 | Before calling any library API, open its installed source or type definition and confirm the signature; after editing, run the relevant test and report exactly what you could not verify. | 5 | 4 | 5 | 3 | 4 | 21 |
| 2 | Never claim done until the test you wrote for the changed behavior passes; quote the exact command and its result, and name anything you could not verify. | 5 | 4 | 5 | 4 | 4 | 22 |
| 3 | After every code change, run the smallest test that exercises it; paste the command and result before saying done, and treat a skipped test as an unfinished task. | 5 | 5 | 5 | 4 | 4 | 23 |
| 4 | When you add a dependency or API call, read the installed package's real signature before writing it; never invent parameters or guess method names. | 5 | 5 | 4 | 4 | 4 | 22 |
| 5 | Before reporting done, run the project's own test command and show its final output; if you cannot run it, say so instead of inferring success from the diff. | 5 | 5 | 5 | 4 | 5 | 24 |
| 6 | Prefer the smallest change that fixes the failing test; delete scaffolding you added for exploration before finishing, and never rewrite code you did not need to touch. | 5 | 4 | 3 | 3 | 4 | 19 |
| 7 | Verify every SDK call against the installed package's type definitions, then run the test that covers your change and report its exact result before claiming completion. | 5 | 5 | 5 | 4 | 4 | 23 |
| 8 | Before claiming done, run the test that covers your change and paste its output; if you could not run it or verify an API call against the installed source, say so plainly. | 5 | 4 | 5 | 3 | 4 | 21 |
| 9 | Before you write any API call, read the installed package's real signature; before you say done, run the test and show its output—never claim what you did not verify. | 5 | 4 | 5 | 4 | 4 | 22 |
| 10 | Run the test that covers your change and paste its output before saying done; if you cannot run it, say exactly what stayed unverified. | 5 | 5 | 5 | 5 | 4 | 24 |
| 11 | Before saying done, run the project's test command and paste its final output; if you cannot run it, state exactly what remains unverified. | 5 | 5 | 5 | 5 | 5 | 25 |
| 12 | Before saying done: read the installed library's actual signature for every call you added, run the test that covers the change, and state exactly what you could not verify. | 5 | 4 | 5 | 4 | 5 | 23 |

**Winner: #11 (final wording uses "the test that covers your change" instead of "the project's test command", so it works in repos with no one canonical test command; same paste-ready shape).** It is an instruction, names the exact behavior (run the covering test, paste final output, state unverified work), closes the verification and honesty loops a coding agent skips, is 142 characters, and reads like a review comment a staff engineer actually leaves.
