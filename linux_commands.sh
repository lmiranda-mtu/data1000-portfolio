#!/bin/bash
# Run in the folder that holds houghton_snow_raw.csv
head -n 6 houghton_snow_raw.csv                      # first rows
wc -l houghton_snow_raw.csv                          # 137 lines = header + 136 winters
(head -n 1 houghton_snow_raw.csv; grep -E '^(19[7-9]|20)' houghton_snow_raw.csv) > sample_since_1970.csv
wc -l sample_since_1970.csv
awk -F, 'NR>1 && $10==""' houghton_snow_raw.csv      # winters with no total
tail -n +2 houghton_snow_raw.csv | awk -F, '$10!=""' | sort -t, -k10 -nr | head -n 5   # snowiest winters
