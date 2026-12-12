# 3 · Diagrams and pictures

<!-- Made-up example. Monsoon Air is not a real airline. -->

In a real client folder, this folder holds the three files C4 Lens downloads: `c4-context.svg`, `c4-container.png` and `c4-model.json`. C4 Lens needs a Vercel AI Gateway key, so for this example the two diagrams were drawn by hand from `3-architecture.md`, in the same shape.

## System Context

```mermaid
flowchart LR
    P([Passenger]) -->|taps Accept or Change| R[Monsoon Air rebooking agent]
    D([Duty manager]) -->|approves vouchers over ₹5,000| R
    S[Schedule feed] -->|cancelled flight| R
    R -->|reads passengers, holds and books seats| B[Booking system]
    R -->|sends offers| M[Monsoon Air app and SMS]
```

## Container

```mermaid
flowchart LR
    S[Schedule feed] --> A[Rebooking agent<br/>OCI Generative AI Agents]
    A --> F[Fare rules search<br/>Oracle AI Database 26ai]
    A --> T[Booking tools<br/>OCI Functions]
    T --> B[Booking system API]
    A --> O[Offers<br/>app and SMS]
    A --> Q[Approval queue<br/>staff screen]
    A --> L[Logs<br/>OCI Logging]
```
