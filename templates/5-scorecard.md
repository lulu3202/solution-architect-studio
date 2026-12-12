# 5 · 5-pillar trustworthy agent scorecard

<!-- Design plan: run /sa-review before code. Code review: run /agent-scorecard in the agent's repo once it's built. -->
<!-- Each decision line: "<ID> <short name>: Planned, Not planned or N/A. <where in code, or what to add>." -->

## Agent

<!-- What the agent does, its tools, and which tools change things. -->

## Stage

<!-- Design plan or Code review. -->

## Design

- D1 Only the tools the job needs:
- D2 Policy facts in config, enforced in code:
- D3 Required step order enforced in the loop:
- D4 Model proposes, code decides:
- D5 Expected behaviour written first:

## Control

- C1 Kill switch before every call:
- C2 Unrequested actions go to a person:
- C3 High-impact actions wait for a yes:
- C4 Only a person can say yes:
- C5 The tool itself needs a real yes:

## Recover

- R1 Changes recorded where the model can't touch:
- R2 Check the record, not the agent:
- R3 One logged step to undo:
- R4 Putting back faces the same checks:
- R5 Undo rehearsed, nothing else changed:

## Prove

- P1 One trace per request:
- P2 Every refusal recorded and counted:
- P3 Final answer checked against what ran:
- P4 Tests scored in code against prior answers:
- P5 pass^k, not pass@k:

## Operate

- O1 A log no reset can erase:
- O2 Every change traces to who and why:
- O3 Daily counts by type:
- O4 Plain rules flag what shouldn't exist:
- O5 Alerts reach a person; tests rerun on change:

## First gap

<!-- The first decision that isn't Planned, in order D1 to O5, as a change to the design. Never a prompt rule. -->

## Code review

<!-- Once the agent is built: the score and first fix from /agent-scorecard. Otherwise: Not run yet. -->

## Not checked

<!-- What this review couldn't check. -->
