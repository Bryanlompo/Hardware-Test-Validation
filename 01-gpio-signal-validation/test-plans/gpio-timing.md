# GPIO Timing Test Plan

DUT: simulated STM32C031C6, PA5. Capture D0 with Wokwi logic analyzer. Use complete rising-edge to rising-edge cycles; exclude incomplete boundary cycles and flag unknown states.

| ID | Parameter | Nominal | Acceptance |
|---|---|---|---|
| TC-001 | HIGH | 50 ms | 49.5–50.5 ms |
| TC-002 | LOW | 150 ms | 148.5–151.5 ms |
| TC-003 | Period | 200 ms | 198–202 ms |
| TC-004 | Frequency | 5 Hz | 4.95–5.05 Hz |
| TC-005 | Duty cycle | 25% | 24.75–25.25% |

Apply acceptance limits per complete cycle. Capture at least 300 complete cycles for the extended test; report min, max, mean, standard deviation and peak-to-peak period jitter. A separate jitter requirement has not yet been defined. No results recorded yet.
