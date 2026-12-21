# Memo: Where the 10-minute promise breaks

**To:** Regional Operations Director | **From:** Operations Analytics | **Date:** 21 December 2026

## Problem
Only 77.9025% of 8734 orders arrived within 10 minutes. A city-wide average cannot say where to spend on three fixes.

## Challenge
The extract had 60 duplicate rows, 266 blank delivery times and impossible values, all handled by fixed rules. The worst cells are:

- Andheri Evening: 8.2627% on time
- Koramangala Evening: 30.5785%
- Whitefield Lunch: 51.4986%

Their gap to other orders is statistically clear, but we picked them because they looked worst, so the test overstates the evidence.

## Resolution
Estimated minutes saved over four weeks, in recommended order:

1. Evening rider capacity: 7017.7456
2. Delivery radius shorter by 0.5 km: 9028.5037
3. Faster fruit and vegetable picking: 2960.5123

Evening capacity goes first, despite ranking second on minutes, because it targets the two worst cells.

**Caveat:** these are model estimates, not proven effects. Andheri runs 0.9345 minutes slower than predicted; cause unknown. Whitefield Lunch is not directly addressed by any of the three fixes.

**Next step:** the Fleet and Dispatch Lead starts a 2-week randomised evening-capacity test in Andheri and Koramangala on 4 January 2027, tracking on-time rate and rider cost per order in INR.
