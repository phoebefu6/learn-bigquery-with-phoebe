Growth factor G = 1.5638 a month (month 18 = 2,000 x September).

Constructed rows (month 1 = September 2026): analytics_412000042.events_* 9,779 rows, 241.51 logical bytes a row, teaclub_mart.events_flat 9,122 rows, 107.52 logical bytes a row, appsflyer_raw.installs 891 rows, 79.83 logical bytes a row, appsflyer_raw.cost 180 rows, 68.00 logical bytes a row, kettle_ops.orders 594 rows, 94.00 logical bytes a row, kettle_ops.customers 594 rows, 49.27 logical bytes a row, teaclub_mart.customer 588 rows, 104.49 logical bytes a row

Rows at 18 months: raw 54,230,920, flat 50,587,427, installs 4,941,175, cost 998,217, orders 3,294,117, customers 3,294,117, customer 3,260,843

| Rung | Query TiB a month | On-demand | Standard | Enterprise |
|---|---|---|---|---|
| 1. SELECT * | 29.034 TiB | $175.76 | $97.29 | $145.86 |
| 2. Selected columns | 11.367 TiB | $65.25 | $97.29 | $145.86 |
| 3. + partition filter | 1.265 TiB | $2.12 | $97.29 | $145.86 |
| 4. + clustered filter | 0.923 TiB | $0.46 | $97.29 | $145.86 |
| 5. + materialized view | 0.735 TiB | $0.46 | $97.29 | $145.86 |

Per query (billed per run / cost per run):

| Query | 1. SELECT * | 2. Selected columns | 3. + partition filter | 4. + clustered filter | 5. + materialized view |
|---|---|---|---|---|---|
| Revenue tile (dashboard) | 5.07 GiB / $0.0309 | 1.46 GiB / $0.0089 | 18 MB / $0.0001 | 10 MB / $0.0001 | 10 MB / $0.0001 |
| Weekly cohort (dashboard) | 5.07 GiB / $0.0309 | 2.51 GiB / $0.0153 | 433 MB / $0.0026 | 321 MB / $0.0019 | 247 MB / $0.0015 |
| Campaign ROAS (daily) | 893 MB / $0.0053 | 529 MB / $0.0032 | 253 MB / $0.0015 | 253 MB / $0.0015 | 37 MB / $0.0002 |
| Nested event flatten (daily) | 12.20 GiB / $0.0745 | 4.80 GiB / $0.0293 | 60 MB / $0.0004 | 60 MB / $0.0004 | 60 MB / $0.0004 |
| Customer join (daily) | 5.38 GiB / $0.0329 | 1.49 GiB / $0.0091 | 616 MB / $0.0037 | 189 MB / $0.0011 | 189 MB / $0.0011 |
| Reorder model training (weekly) | 325 MB / $0.0969 | 250 MB / $0.0745 | 250 MB / $0.0745 | 250 MB / $0.0745 | 250 MB / $0.0745 |

Rung 5 detail: storage $0.16 a month (13.75 GiB active, 4.70 GiB long-term); CREATE MODEL $0.30 a month (0.000954 TiB); MV refreshes 0.021 TiB; slot-hours 2428.33.

Breaks (each alone, on rung 5):
- drop_part: 17 results change; on-demand $0.46 -> $38.93; query bytes a month 0.735 -> 7.156 TiB; tile 456 MB; cohort 2.04 GiB; roas 529 MB; flatten 4.80 GiB; join 537 MB; train 250 MB
- wrap_part: 8 results change; on-demand $0.46 -> $37.96; query bytes a month 0.735 -> 7.000 TiB; tile 456 MB; cohort 2.04 GiB; roas 37 MB; flatten 60 MB; join 189 MB; train 250 MB
- nested_star: 4 results change; on-demand $0.46 -> $0.46; query bytes a month 0.735 -> 0.737 TiB; tile 10 MB; cohort 247 MB; roas 37 MB; flatten 151 MB; join 189 MB; train 250 MB

Anti-lever (LIMIT 10 on the revenue tile, rung 2): 10 rows on screen, 1.46 GiB billed per run ($0.0089).

Levers (on-demand total):
- months_1: star $0.01; mv $0.01 (std $97.13, ent $145.70)
- months_6: star $0.01; mv $0.01 (std $97.13, ent $145.70)
- months_12: star $6.17; mv $0.03 (std $97.14, ent $145.71)
- months_18: star $175.76; mv $0.46 (std $97.29, ent $145.86)
- dash_5min: star $531.92; cols $204.85; part $17.60; mv $7.62 (std $289.29, ent $433.86)
- dash_15min: star $175.76; cols $65.25; part $2.12; mv $0.46 (std $97.29, ent $145.86)
- dash_hourly: star $42.20; cols $12.91; part $0.46; mv $0.46 (std $25.29, ent $37.86)
- dash_daily: star $0.55; cols $0.46; part $0.46; mv $0.46 (std $2.29, ent $3.36)
- rebuild: mv $0.49 (std $97.33, ent $145.89)

a2 mini (revenue tile, 2,880 runs): star 5.07 GiB, $0.0309/run, 14.25 TiB a month; cols 1.46 GiB, $0.0089/run, 4.10 TiB a month; part 18 MB, $0.0001/run, 0.05 TiB a month; clus 10 MB, $0.0001/run, 0.03 TiB a month; mv 10 MB, $0.0001/run, 0.03 TiB a month
