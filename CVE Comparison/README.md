# CVE Comparison

I compared the IPB and PCT columns of Table 1 on six official ConVul CVE programs. Each program has ten IPB campaigns and ten PCT campaigns.

## Where to start

| I want to… | Open |
|---|---|
| See the cells that match the paper | [results.md](results.md) |
| Build the guest and run one campaign | [REPRODUCE.md](REPRODUCE.md) |
| Read one IPB campaign | [IPB/results/cases](IPB/results/cases) |
| Read one PCT campaign | [PCT/results/cases](PCT/results/cases) |

## How I count a result

A campaign is one full search, not one schedule. I count a line that contains `ERROR: signal 11` as a buggy schedule. The three IPB numbers are, in order, schedules until the first bug, schedules explored, and buggy schedules. PCT uses the first two of those ideas: schedules until the first bug, and buggy schedules, over 10,000 schedules.

Open `metrics.json` inside a repetition for those counts. Open `bound-0.log.gz` through `bound-5.log.gz` for an IPB search, or `pct.log.gz` for a PCT search.
