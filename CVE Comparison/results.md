# Comparison with Table 1

Ten IPB campaigns and ten PCT campaigns were completed for CVE-2009-3547, CVE-2011-2183, CVE-2013-1792, CVE-2015-7550, CVE-2016-7911, and CVE-2016-9806. A campaign is one search. An IPB result is reported as first bug / schedules explored / buggy schedules. A PCT result is reported as first bug / buggy schedules over 10,000 schedules. A line containing `signal 11` is counted as a buggy schedule. A value with `±` is the mean and sample standard deviation of the ten campaigns.

A cell is **matched** when the measured value equals the published value. A cell is **roughly matched** when it is not equal and the absolute relative difference does not exceed 20%. Every cell in those two classes is listed below.

Campaign records are stored at `IPB/results/cases/<CVE>/repNN/metrics.json` and `PCT/results/cases/<CVE>/repNN/metrics.json`.

## Matched results

| Program | Cell | Published | Measured |
|---|---|---|---|
| CVE-2009-3547 | IPB, bounds 0–4 | 3 / 36 / 5 | 3 / 36 / 5 |
| CVE-2013-1792 | IPB, bounds 0–5 | 15 / 321 / 18 | 15 / 321 / 18 |
| CVE-2015-7550 | IPB, first published row, bounds 0–4 | 8 / 73 / 11 | 8 / 73 / 11 |
| CVE-2011-2183 | IPB, bounds 0–4, campaigns 6–10 | 8 / 98 / 11 | 8 / 98 / 11 |
| CVE-2016-9806 | IPB, schedules explored | 226 | 226 |

For CVE-2009-3547 the agreement holds in all ten campaigns on bounds 0 through 4. Inclusion of bound 5 yields 46 schedules and 6 buggy schedules, with the first bug still at schedule 3. For CVE-2013-1792 the three quantities are identical in all ten campaigns. For CVE-2015-7550 the agreement is with the first published row on bounds 0 through 4; inclusion of bound 5 yields 95 schedules and 14 buggy schedules. For CVE-2011-2183 the published cell is reproduced by campaigns 6 through 10. For CVE-2016-9806 the explored-schedule count is identical across the ten campaigns.

## Roughly matched results

| Program | Cell | Published | Measured |
|---|---|---:|---:|
| CVE-2009-3547 | PCT, first bug | 5 | 4 ± 2.7 |
| CVE-2009-3547 | PCT, buggy schedules | 3333 | 3333.4 ± 48.5 |
| CVE-2011-2183 | PCT, first bug | 5 | 4 ± 2.7 |
| CVE-2013-1792 | PCT, first bug | 61 | 56.5 ± 26.1 |
| CVE-2016-7911 | PCT, first bug | 5 | 5.5 ± 3.5 |

## Distinct results

For CVE-2016-7911, IPB records a first bug at schedule 3, 122 schedules explored, and 38 buggy schedules, against the published cell 8 / 204 / 66.

For CVE-2011-2183, PCT records 3333.4 ± 48.5 buggy schedules, against the published count of 394. The first-bug schedule remains near the published value of 5, as reported above.

For CVE-2016-9806, none of the ten IPB campaigns and none of the ten PCT campaigns records `signal 11`. Table 1 reports 84 buggy IPB schedules and 1135 buggy PCT schedules. The IPB schedule total of 226 agrees with the published schedule count.
