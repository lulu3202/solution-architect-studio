# 1 · Discovery checklist

<!-- Made-up example. Monsoon Air is not a real airline, and every figure here is invented. -->

## Client and context

Monsoon Air is a mid-size airline flying domestic routes in India. We're working with the head of customer operations and the airport operations team.

## Business problem

When a flight is cancelled, passengers queue at the desk or wait on hold for hours to be rebooked. Staff rebook them one by one in the booking system, so the last passengers wait the longest and many miss the next good flight.

## Users and their jobs

- **Passengers:** get a new flight, and a hotel or meal if they need one, without queuing.
- **Airport staff:** approve the costly cases and help passengers the agent can't.
- **Operations control:** see how a cancellation is being handled while it happens.

## Goals and success measures

- Every passenger on a cancelled flight gets a rebooking offer within 15 minutes.
- At least 70% of passengers accept the first offer.
- Desk queues during a cancellation drop by half.

## Current process and systems

Staff use the booking system's rebooking screen, look up fare rules in a PDF manual, and issue hotel and meal vouchers on paper. Passengers hear about the cancellation by SMS.

## Data sources

- **Booking system:** passengers, bookings and seats. Owned by IT, clean, holds personal data.
- **Flight schedule:** live departures and seats left. Owned by operations control.
- **Fare rules and passenger rights policy:** about 400 pages of PDFs. Owned by revenue management, partly out of date.
- **Voucher records:** paper today, so no data.

## Volumes and performance

About 60 cancellations a week, with up to 180 passengers each. A bad weather day can bring 40 cancellations at once. An offer must reach a passenger within 15 minutes of the cancellation.

## Security, privacy and compliance

Passenger names, phone numbers and booking references are personal data and must stay in India. Passenger rights rules for cancellations must be followed. Every booking change needs a record of who or what made it.

## Integrations

Read and write bookings through the booking system's API. Read the flight schedule through an event feed. Send offers through the Monsoon Air app and SMS.

## Budget and constraints

Monsoon Air already runs on OCI, so the design should stay there. There's no in-house machine learning team. The agent may never book a passenger without the passenger saying yes.

## Stakeholders and decision makers

- **Head of customer operations:** sponsor and final decision.
- **IT lead:** owns the booking system and its API.
- **Airport duty managers:** approve vouchers today and will approve the costly ones later.

## Risks and unknowns

- The fare rules PDFs disagree with each other in places.
- The booking system API may not handle 40 cancellations of rebooking at once.
- Passengers may not trust an offer that comes from an agent.

## Open questions

- Which voucher amount needs a person to approve it?
- Can the agent offer seats on partner airlines?
- Who updates the fare rules when they change?
