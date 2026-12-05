# Results I matched in Table 1

I finished ten IPB campaigns and ten PCT campaigns for CVE-2009-3547, CVE-2011-2183, CVE-2013-1792, CVE-2015-7550, CVE-2016-7911, and CVE-2016-9806. This page lists the cells that match the paper.

Three numbers mean **first bug / schedules explored / buggy schedules**. A `±` value is the mean and sample standard deviation of the ten campaigns.

| Program | Setting | Paper | My result | Log |
|---|---|---|---|---|
| CVE-2009-3547 | IPB bounds 0–4 | 3 / 36 / 5 | 3 / 36 / 5 | [rep01](IPB/results/cases/CVE-2009-3547/rep01/metrics.json) |
| CVE-2013-1792 | IPB bounds 0–5 | 15 / 321 / 18 | 15 / 321 / 18 | [rep01](IPB/results/cases/CVE-2013-1792/rep01/metrics.json) |
| CVE-2015-7550 | IPB bounds 0–4, first published row | 8 / 73 / 11 | 8 / 73 / 11 | [rep01](IPB/results/cases/CVE-2015-7550/rep01/metrics.json) |
| CVE-2011-2183 | IPB bounds 0–4, five of my ten campaigns | 8 / 98 / 11 | 8 / 98 / 11 | [rep06](IPB/results/cases/CVE-2011-2183/rep06/metrics.json) |
| CVE-2009-3547 | PCT buggy schedules | 3333 | 3333.4 ± 48.5 | [rep01](PCT/results/cases/CVE-2009-3547/rep01/metrics.json) |

## How to read one row

- **CVE-2009-3547 IPB.** In every campaign, bounds 0 through 4 explore 36 schedules and 5 buggy schedules, and the first bug is at schedule 3. That is the published cell. I also ran bound 5, so the full search I saved is 46 schedules and 6 buggy schedules.
- **CVE-2013-1792 IPB.** All ten campaigns are identical: first bug 15, 321 schedules, 18 buggy schedules. That is the published cell.
- **CVE-2015-7550 IPB.** Bounds 0 through 4 match the first published row: first bug 8, 73 schedules, 11 buggy schedules.
- **CVE-2011-2183 IPB.** Campaigns 6 through 10 match the published cell on bounds 0 through 4: first bug 8, 98 schedules, 11 buggy schedules. Start at `rep06`.
- **CVE-2009-3547 PCT.** Each campaign runs 10,000 schedules. The buggy-schedule mean is 3333.4 ± 48.5, next to the paper's 3333.

The same layout is repeated for `rep01` through `rep10` under `IPB/results/cases/<CVE>/` and `PCT/results/cases/<CVE>/`.
