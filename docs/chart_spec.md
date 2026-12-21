# Chart Specifications

Palette for all charts: colour-blind-safe blue (#0072B2), orange (#D55E00) and grey (#999999). No rainbow.

## Chart 1: Where does the promise break?
- **Type and rule:** sorted horizontal bar (comparison across categories).
- **Axes:** x = on-time rate (%), y = cluster and time band.
- **Baseline:** zero, so bar length matches the value (lie factor 1).
- **Colour:** orange for the three bottlenecks, grey for the fourth cell.

| cell | on_time_pct |
|---|---:|
| Andheri \| Evening | 8.2627 |
| Koramangala \| Evening | 30.5785 |
| Whitefield \| Lunch | 51.4986 |
| Powai \| Evening | 70.1717 |

## Chart 2: Which fix saves the most?
- **Type and rule:** sorted horizontal bar (comparison).
- **Axes:** x = estimated minutes saved in four weeks, y = fix.
- **Baseline:** zero; a cut axis would exaggerate the differences.
- **Colour:** blue for the recommended first fix, grey for the others.

| fix | minutes_saved |
|---|---:|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## Chart 3: Which cluster does the model fail to explain?
- **Type and rule:** diverging bar (comparison against a reference of zero).
- **Axes:** x = mean residual (minutes), y = cluster.
- **Baseline:** zero in the centre, separating slower from faster than predicted.
- **Colour:** orange above the +0.5 flag, grey otherwise.

| cluster | residual |
|---|---:|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

## Dashboard layout
Tiled layout: Chart 1 across the top, Charts 2 and 3 side by side below. Clicking a cell in Chart 1 filters Chart 3 to that cluster. Chart 2 stays network-wide because its estimates cover all orders. The reader gets one city filter (Mumbai or Bengaluru), which applies to Charts 1 and 3.
