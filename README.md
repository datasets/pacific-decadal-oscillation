The Pacific Decadal Oscillation, the North Pacific's long climate cycle, has been in its cool phase every month since January 2020: 83 months in a row to November 2026, the longest run since the record begins in 1854. This dataset gives NOAA's PDO index for every month, with yearly averages and a list of every unbroken warm or cool spell.

## What stands out

- **The current spell beats the old record by almost two years.** The longest cool run before it lasted 60 months, from July 1948 to June 1953.
- **2024 was the most negative year on record,** averaging −2.6. Four of the seven most negative years since 1854 are 2022 to 2025.
- **July 2025 was the most negative month,** at −4.2, ahead of October 2024 at −3.8.
- **It swings for decades, not years.** Warm months dominated from the late 1970s to the late 1990s; cool months have dominated since.

When the index is negative, water along the west coast of North America is unusually cool and the middle of the North Pacific unusually warm. When it is positive the pattern reverses. The two phases go with different weather across the Pacific and North America, much as El Niño and La Niña do.

## Data

- `data/pdo-monthly.csv`: the index for each month since January 1854.
- `data/pdo-annual.csv`: the average for each complete year and how many of its months were negative.
- `data/pdo-runs.csv`: every unbroken run of positive or negative months, with its start, end and length.

The index has no unit: zero means neither phase, and larger numbers in either direction mean a stronger pattern. It sits below zero more often than above it, in 63% of months since 1854. A few months come out at exactly zero and are listed as their own one-month runs.

## Caveats

The yearly ranking is close: 2024 averaged −2.59 against −2.45 in 1894, and other versions of the index put 1894 first. The current run is the longest in those versions too. Ship measurements were sparse in the 19th century, so the early decades are less certain. NOAA's index is computed from its reconstructed sea surface temperatures (ERSST version 5) and follows the older University of Washington PDO index closely, but the two are not identical. The latest months can be revised.

## Source and licence

NOAA National Centers for Environmental Information, [Pacific Decadal Oscillation](https://www.ncei.noaa.gov/access/monitoring/pdo/), ERSST v5, retrieved 22 December 2026. A work of the US federal government, in the public domain in the United States. The yearly averages and the runs are our calculations.

## Upkeep

Updated monthly. A GitHub Actions job rebuilds the files with `python3 scripts/build.py` after NOAA adds the latest month, checks them and commits. The figures quoted above are to November 2026.
