# 6 · Proposal and SOW

<!-- Made-up example. Monsoon Air is not a real airline. -->

## Client

Monsoon Air. The head of customer operations sponsors the work and signs it off.

## Background

When a flight is cancelled, passengers queue at the desk or wait on hold for hours to be rebooked. Staff rebook them one by one, so the last passengers wait the longest and many miss the next good flight.

## Objectives

Pilot a rebooking agent at one airport that:

- offers every passenger on a cancelled flight a new flight within 15 minutes,
- gets at least 70% of passengers to accept the first offer,
- cuts desk queues during a cancellation by half.

## In scope

- A rebooking agent on OCI Generative AI Agents for one airport's cancellations.
- Booking tools that read passengers, hold seats and book, through the booking system API.
- Fare rules search over the cleaned-up fare rules and passenger rights policy.
- Offers in the Monsoon Air app and by SMS, with Accept and Change buttons.
- An approval queue for vouchers over ₹5,000.
- Tests on 50 past cancellations, shadow mode, and go-live at the pilot airport.

## Out of scope

- Seats on partner airlines.
- Refunds and complaints.
- Cleaning up the fare rules (Monsoon Air's revenue management team does this).
- Changes to the booking system itself.

## Deliverables

- The working agent and its booking tools, in Monsoon Air's OCI account.
- A test set of 50 cancellations with expected offers, and its results.
- A shadow mode report comparing the agent's offers with staff's.
- A runbook for operations control: how to stop the agent, undo a booking and read the logs.
- A full scorecard review of the agent's code.

## Approach and phases

1. **Prepare:** confirm the booking system API can hold seats, load the cleaned fare rules, and write the 50 test cases. Hands over the test set.
2. **Build:** build the agent, the tools, the approval queue and the safety checks from the design plan. Hands over a working agent in a test environment.
3. **Test:** run the 50 cases several times each, fix what fails, and run the scorecard on the code. Hands over the test results and scorecard.
4. **Shadow:** run the agent on real cancellations without sending offers, and compare with staff. Hands over the shadow mode report.
5. **Go live:** switch on offers at the pilot airport, with duty managers watching. Hands over the runbook.

## Roles and responsibilities

- **Us:** design, build, testing, shadow mode and the runbook.
- **Head of customer operations:** decisions on scope and go-live.
- **IT lead:** booking system API access and the OCI account.
- **Revenue management:** the cleaned-up fare rules.
- **Duty managers:** voucher approvals and feedback in shadow mode.

## Assumptions

- The booking system API can hold a seat for 15 minutes.
- The fare rules are cleaned up before the Test phase.
- Monsoon Air pays its own OCI running costs, estimated in `4-cost.md`.
- Passenger data stays in an India region.

## Acceptance criteria

- The agent passes all 50 test cases on every run.
- In shadow mode, its offers match or beat staff's for at least 70% of passengers.
- No booking happens without the passenger's Accept, and no voucher over ₹5,000 without a duty manager.
- Operations control can stop the agent and undo a booking using the runbook.

## Commercials

To be filled in by the architect.

## Risks

- **Fare rules not ready:** testing waits for them, so we start writing test cases on the parts already agreed.
- **Booking system API too slow on bad days:** we test it at 40 cancellations early, in the Prepare phase.
- **Passengers don't trust the offer:** shadow mode and the pilot airport show it before a wider launch.

## Next steps

1. Monsoon Air reviews this proposal and the solution write-up.
2. We agree the commercials.
3. The IT lead gives booking system API access, and the Prepare phase starts.
