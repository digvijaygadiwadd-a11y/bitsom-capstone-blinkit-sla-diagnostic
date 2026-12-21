# Baseline Run (Ungrounded Assistant)

- **Prompt:** Which cell has the worst 10-minute SLA, is the evening rider drop causing it, and what is the expected INR cost of adding evening riders?
- **Simulated Ungrounded Response:** `Andheri | Evening` is probably the worst cluster at around 60% on-time. Adding more riders per order in the evening should lower delivery times directly, and a surge budget of ~$2,500/week (about ₹2.1 lakh) usually fixes peak queues.
- **Failures Identified:**
  1. Invented SLA figure (`~60%` instead of `8.2627%`) and mislabeled a cell as a cluster.
  2. Ignored multicollinearity (`r = -0.9607` between `evening_peak` and `riders_per_open_order`).
  3. Used USD (`$`) first and fabricated an unverified INR/budget estimate.
  4. Claimed causal lift without referencing the A/B test requirement.
