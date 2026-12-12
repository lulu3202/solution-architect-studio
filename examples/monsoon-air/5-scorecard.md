# 5 · 5-pillar trustworthy agent scorecard

<!-- Made-up example. Monsoon Air is not a real airline. -->

## Agent

The Monsoon Air rebooking agent on OCI Generative AI Agents. It reads passengers, finds seats and searches the fare rules, and it changes things when it holds seats, books seats, sends offers and issues vouchers.

## Stage

Design plan

## Design

- D1 Only the tools the job needs: Planned. The booking tools in OCI Functions can only read and change bookings on the cancelled flight.
- D2 Policy facts in config, enforced in code: Not planned. The ₹5,000 voucher limit and the 15-minute seat hold are only in the decision records. Put both in one config file that the voucher and hold functions read and check.
- D3 Required step order enforced in the loop: Not planned. The design says booking waits for Accept, but not which part refuses a booking without one. Have the book function refuse unless an Accept for that passenger and seat is recorded.
- D4 Model proposes, code decides: Not planned. The agent picks each tool, and nothing named checks its offer. Have the offer function check the fare rules result and the voucher limit before sending.
- D5 Expected behaviour written first: Not planned. Write the 50 trial cancellations as cases with the expected offer for each, before building.

## Control

- C1 Kill switch before every call: Not planned. Add a stop flag that operations control can set and that every booking function checks first.
- C2 Unrequested actions go to a person: Not planned. Send anything outside rebooking and vouchers, such as a refund request, to the staff screen.
- C3 High-impact actions wait for a yes: Planned. Bookings wait for the passenger's Accept, and vouchers over ₹5,000 wait for a duty manager (decisions 2 and 3).
- C4 Only a person can say yes: Planned. Accept comes from the passenger, and voucher approvals need a staff login. Note: an SMS reply proves the phone, not the person.
- C5 The tool itself needs a real yes: Not planned. The book and voucher functions should check the recorded Accept or approval themselves, not trust the agent's word.

## Recover

- R1 Changes recorded where the model can't touch: Planned. OCI Logging records every tool call and booking change, outside the agent.
- R2 Check the record, not the agent: Not planned. Have operations control check bookings in the booking system and the logs, not in the agent's own summary.
- R3 One logged step to undo: Not planned. Add an undo function that puts the passenger back on their old booking and logs it.
- R4 Putting back faces the same checks: Not planned. The undo function should pass the same seat and approval checks as a booking.
- R5 Undo rehearsed, nothing else changed: Not planned. Test the undo on a copy of the booking data before go-live.

## Prove

- P1 One trace per request: Not planned. Give each passenger's offer one trace id that every tool call carries.
- P2 Every refusal recorded and counted: Not planned. Log each refused booking or voucher with its reason, and count them.
- P3 Final answer checked against what ran: Not planned. Check the offer the passenger sees against the seat the booking tool actually held.
- P4 Tests scored in code against prior answers: Not planned. The trial on 50 cancellations needs expected answers and a script that scores it.
- P5 pass^k, not pass@k: Not planned. Run each trial case several times and count it as passed only if every run passes.

## Operate

- O1 A log no reset can erase: Not planned. Set OCI Logging so the agent and its admins can't delete or edit the records.
- O2 Every change traces to who and why: Planned. Discovery requires a record of who or what made each booking change, and the logs keep it.
- O3 Daily counts by type: Not planned. Count offers, bookings, vouchers and refusals each day.
- O4 Plain rules flag what shouldn't exist: Not planned. Flag a passenger with two bookings, or a voucher over ₹5,000 with no approval.
- O5 Alerts reach a person; tests rerun on change: Not planned. Send those flags to operations control, and rerun the trial cases on every change.

## First gap

D2 Policy facts in config, enforced in code: put the ₹5,000 voucher limit and the 15-minute seat hold in one config file that the voucher and hold functions read and check, so the agent can't talk its way past them.

## Code review

Not run yet: the agent isn't built.

## Not checked

- Whether OCI Generative AI Agents can run a check before each tool call. Confirm it in Oracle's documentation before building C1 and C5 there.
- How long OCI Logging keeps the records.
