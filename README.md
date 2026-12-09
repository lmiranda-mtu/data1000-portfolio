# Is Houghton Getting Less Snow? (DATA 1000 Final Portfolio)

**Author:** Laureano Miranda Sauma

## 1. Question

**Scientific goal:** to find out how seasonal snowfall in Houghton, Michigan, has changed since 1890.

**How I came up with it:** I chose this topic because it has not snowed much in Houghton so far this season (as of December 8, 2026). That made me wonder whether this is part of a long-term change or just normal variation between winters. This data does not include the 2026-27 season, so it cannot tell how unusual this season is.

**How the question evolved:** my starting question was whether snowfall in Houghton has changed over time. A single trend line over the whole record shows an increase, but the 10-winter average rises and then stops rising. So the question became: **Has seasonal snowfall in Houghton changed since 1890, and is that trend still continuing?**

**What I want to estimate:** the average change in seasonal snowfall (inches per decade), and whether a trend fitted to older winters can predict recent ones.

## 2. Getting the Data

**Source:** [Michigan Tech snowfall records](https://www.mtu.edu/alumni/favorites/snowfall/monthly/), accessed December 8, 2026. The table was copied from the web page into a CSV file with the help of an AI assistant.

**Scope:** monthly (October to May) and total snowfall in inches, for 136 winters from 1890-91 to 2025-26. The analysis uses the 134 complete winters; 2021-22 and 2025-26 are incomplete.

### Linux command line

I used these commands to inspect the file and select a smaller sample (winters since 1970). The full script is in `linux_commands.sh`.

```bash
head -n 6 houghton_snow_raw.csv
wc -l houghton_snow_raw.csv
(head -n 1 houghton_snow_raw.csv; grep -E '^(19[7-9]|20)' houghton_snow_raw.csv) > sample_since_1970.csv
wc -l sample_since_1970.csv
```

![Linux output](images/linux.png)

### Ethics of using a subset

A subset can change the conclusion. In this data, 1930-1979 shows a strong increase (+23.4 inches per decade), while 1980-2024 shows no statistically significant trend (-6.5, p = 0.30). Someone could choose the start and end years to support the story they prefer. To avoid this, I use the sample of winters since 1970 only to demonstrate the command line, I base the conclusions on all complete winters, and I report which years each result covers and why winters were excluded.

### Data wrangling with OpenRefine

Changes made:
- Standardized 4 values in `Winter` (`2025–26` with a different dash, `1999-2000`, `1960-1961`, `1899-1900`).
- Renamed 8 columns (for example, `Oct.` to `Oct` and `Total Inches` to `Total`).
- Converted the monthly and total columns to numbers.
- Added a `Complete` column to flag incomplete winters. Missing values were left blank, not replaced with zero.

**Before** (changed: `Winter` values and column names)

![Before tidying](images/before.png)

**After** (red: standardized `Winter`; blue: column headers, all renamed except `May`; orange: values converted to numbers; purple: new `Complete` column)

![After tidying](images/after.png)

## 3. Exploring the Data

Across 134 complete winters, the mean is 178.1 inches and the median 170.4. The range goes from 81.3 inches (1930-31) to 355.9 inches (1978-79).

Observations:
- January (50.7 inches on average) and December (45.6) are the snowiest months.
- Over the full record, the largest increases are in January (+3.0 inches per decade), December and February (about +2.0 each). October, November and May show no significant trend.
- Median snowfall rose from 134 inches (1890-1919) to 218 inches (1980-2009), and was 185 inches in 2010-2024. The last group has only 14 winters.
- In 14 winters the published total differs from the sum of the months by more than 0.1 inch (30 inches in 1971-72). I used the published total.
- The source of the measurements changed in 2000, 2004 and 2022, and the page does not say who measured before 2000.

New hypotheses: part of the long-term change may come from changes in where or how snow was measured. Changes in Lake Superior ice cover or temperature could also affect lake-effect snow. This data cannot test either idea.

## 4. Modeling the Data

I fitted a simple linear regression: total snowfall as a function of the year in which the winter began.

| Winters | n | Change (inches per decade) | R² | p-value |
|---|---|---|---|---|
| 1890-2024 | 134 | +8.6 | 0.34 | < 0.001 |
| 1930-1979 | 50 | +23.4 | 0.41 | < 0.001 |
| 1980-2024 | 44 | -6.5 | 0.03 | 0.30 |

**Testing the model:** I fitted the line to 1890-1999 and used it to predict the 24 complete winters from 2000 to 2024. The mean absolute error was 61 inches, and the line predicted about 50 inches too much on average. Simply using the 1890-1999 mean did better (error of 41 inches). The older upward trend did not continue.

**Limitations:** one straight line does not describe the whole record well. Neighboring winters are also somewhat correlated (0.24 in the residuals), so the p-values are probably optimistic.

## 5. Results and Visualization

![Figure 1](images/fig1_trend.png)

Figure 1 shows an overall increase, mostly between the 1930s and the late 1970s, with large differences from one winter to the next.

![Figure 2](images/fig2_periods.png)

Figure 2 shows that the later periods are snowier than the early ones. The median of 2010-2024 is lower than that of 1980-2009 but still well above the early periods.

## 6. Conclusion

Houghton's recorded snowfall is higher today than around 1900, but the data do not show a continuing increase. Since 1980 there is no clear trend in either direction, so this record does not show that Houghton is getting significantly less snow.

**What should be noted:** changes in measurement source mean the differences cannot be attributed to climate alone.

**Recommendations:** do not extend the long-term line to forecast future winters. A next step would be to compare these values with one consistently measured weather station and to add temperature and lake ice data.

## Sources

- Michigan Technological University, [Snowfall Records](https://www.mtu.edu/alumni/favorites/snowfall/monthly/). Totals from 2022 on are credited to Keweenaw County Online, 2004-2022 to the Keweenaw Research Center, and 2000-2003 to John Dee.
- Tools: OpenRefine, Linux command line, Python (pandas, SciPy, Matplotlib), and an AI assistant (Claude) for data collection, analysis code and drafting.
