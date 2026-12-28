# Menstrual Cycle and Oral Contraceptive Use

I am a student at Sabancı University, and this is my DSA210 term project.

This project explores the relationship between oral contraceptive use and menstrual bleeding patterns using my personal records collected over a 16-month period, from August 2025 to November 2026. The main focus is on the relationship between missed contraceptive pills and menstrual flow intensity.

## Contents

- [Motivation](#motivation)
- [Project Goal](#project-goal)
- [Research Question](#research-question)
- [Working Hypothesis](#working-hypothesis)
- [Data Sources and Preprocessing](#data-sources-and-preprocessing)
- [Exploratory Data Analysis](#exploratory-data-analysis)
- [Sensitivity Analysis](#sensitivity-analysis)

---

## Motivation

While tracking my menstrual cycle, I noticed that both my bleeding intensity and my consistency in taking oral contraceptives varied from month to month. Some months, I experienced heavy bleeding, while in others, I experienced very light or no bleeding at all.

These observations made me curious about whether there was a relationship between missed contraceptive pills and changes in my menstrual bleeding patterns. I decided to use my personal records to investigate this relationship from a data science perspective.

## Project Goal

The goal of this project is to investigate whether irregular oral contraceptive use is associated with changes in menstrual bleeding patterns.

More specifically, I aim to:

- Examine the relationship between missed pills and bleeding intensity.
- Explore variations in menstrual cycle length and period duration.
- Compare bleeding patterns during months with and without oral contraceptive use.
- Identify potential patterns in my personal menstrual health data.

## Research Question

How does menstrual flow intensity vary with the number of missed oral contraceptive pills per month?

## Working Hypothesis

I hypothesize that very light or absent bleeding is more common during months when I miss at least one contraceptive pill compared to months when I do not miss any pills.

---

## Data Sources and Preprocessing

The dataset used in this project consists entirely of my personal menstrual cycle and oral contraceptive usage records, covering the period between August 2025 and November 2026.

The records were organized in Google Sheets and converted into three separate CSV files to make the data easier to process and analyze.

### 1. Menstrual Cycle Data

[View periods.csv](data/periods.csv)

This dataset contains information about my menstrual periods, including:

- Period start date
- Period end date
- Period duration in days
- Cycle length
- Date confirmation status

Period duration was calculated by including both the start and end dates. Cycle length was calculated as the number of days between the starting dates of consecutive periods.

### 2. Bleeding Intensity Data

[View flow_intensity.csv](data/flow_intensity.csv)

This dataset contains information about menstrual bleeding intensity, categorized as follows:

| Category | Description |
|----------|-------------|
| None | No bleeding |
| Very Light | Minimal bleeding |
| Normal | Usual bleeding intensity |
| Heavy | Heavier than usual bleeding |

An additional column was included to distinguish directly reported bleeding intensity from assumed normal values.

### 3. Oral Contraceptive Usage Data

[View pill_use.csv](data/pill_use.csv)

This dataset contains monthly information about my oral contraceptive use, including:

- Whether oral contraceptives were used
- Number of missed pills
- Delays in restarting a pill pack

Pill usage is represented as a binary variable, where 1 indicates contraceptive use and 0 indicates no contraceptive use.

### Data Preprocessing

The following preprocessing steps were applied:

- Standardizing date formats across datasets.
- Organizing the records in chronological order.
- Calculating period durations and cycle lengths.
- Distinguishing missing values from zero values.
- Identifying approximate and unconfirmed dates.
- Separating directly reported and assumed bleeding intensity values.
- Organizing the data into three CSV files for further analysis.

---

## Exploratory Data Analysis

After organizing and preprocessing my personal records, I conducted an exploratory data analysis (EDA) to better understand the relationship between oral contraceptive use and menstrual bleeding patterns.

The dataset covers 16 months, from August 2025 to November 2026, and includes 13 recorded bleeding episodes.

The complete analysis and Python code can be found in the following notebook:

[View Data Visualization and Analysis Notebook](data_visualization.ipynb)

### 1. Descriptive Statistics

Before investigating the relationship between missed pills and bleeding intensity, I calculated descriptive statistics to understand the general characteristics of my dataset.

| Variable | Count | Mean | Std | Min | 25% | Median | 75% | Max |
|----------|------:|-----:|----:|----:|----:|-------:|----:|----:|
| Cycle Length (days) | 12 | 36.75 | 15.09 | 20 | 27.75 | 33 | 39.50 | 72 |
| Period Duration (days) | 11 | 4.73 | 0.65 | 3 | 5 | 5 | 5 | 5 |
| Missed Pills per Month | 14 | 0.79 | 0.80 | 0 | 0 | 1 | 1 | 2 |

[View Descriptive Statistics](descriptive_statistics.csv)

The average interval between consecutive bleeding episodes was 36.75 days, while the median was 33 days. The difference between these values can be explained by a few unusually long intervals.

The average period duration was approximately 4.73 days. Two episodes with uncertain end dates were excluded from this calculation.

During the 14 months in which I used oral contraceptives, I missed an average of 0.79 pills per month.

### 2. Monthly Missed Pills

![Monthly Missed Pills](figures/missed.png)

Throughout the observation period, I missed a total of 11 contraceptive pills.

- **6 months:** No missed pills.
- **5 months:** One missed pill.
- **3 months:** Two missed pills.

June and July 2026 were excluded from this calculation because I did not use oral contraceptives during these months.

### 3. Distribution of Bleeding Intensity

![Bleeding Intensity Distribution](figures/flow.png)

I examined the distribution of bleeding intensity during months in which I used oral contraceptives.

| Bleeding Intensity | Frequency | Percentage |
|-------------------|----------:|-----------:|
| None | 2 | 22.22% |
| Very Light | 1 | 11.11% |
| Normal | 1 | 11.11% |
| Heavy | 5 | 55.56% |

Five months with assumed normal bleeding intensity were excluded from the primary analysis to avoid treating estimated values as directly reported observations.

Heavy bleeding was the most frequently reported category among the remaining nine months.

### 4. Menstrual Cycle Length Over Time

![Cycle Length](figures/intervals.png)

The intervals between consecutive bleeding episodes ranged from 20 to 72 days.

- **Shortest interval:** 20 days
- **Longest interval:** 72 days
- **Average interval:** 36.75 days
- **Median interval:** 33 days

The longest interval occurred during a period that included two consecutive months without oral contraceptive use. This observation requires further investigation before drawing any conclusions about the relationship between contraceptive use and bleeding intervals.

### 5. Period Duration Over Time

![Period Duration](figures/duration.png)

Period duration remained relatively consistent throughout the observation period, ranging from 3 to 5 days.

Nine out of the eleven bleeding episodes with confirmed end dates lasted five days.

Compared to the variation in bleeding intervals, period duration showed less variability.

### 6. Missed Pills and Bleeding Intensity

![Missed Pills and Bleeding Intensity](figures/comparison.png)

To explore my working hypothesis, I divided the observations into two groups:

- Months with no missed contraceptive pills.
- Months with at least one missed contraceptive pill.

I then compared the proportion of months with very light or absent bleeding between these two groups.

| Group | Total Months | Very Light or Absent Bleeding | Percentage |
|-------|-------------:|------------------------------:|-----------:|
| No missed pills | 4 | 1 | 25% |
| At least one missed pill | 5 | 2 | 40% |

The results show a difference of 15 percentage points between the two groups.

I also examined the relationship according to the exact number of missed pills.

| Missed Pills | Total Months | Very Light or Absent Bleeding | Percentage |
|-------------:|-------------:|------------------------------:|-----------:|
| 0 | 4 | 1 | 25.00% |
| 1 | 2 | 0 | 0.00% |
| 2 | 3 | 2 | 66.67% |

Although the overall comparison is consistent with my initial hypothesis, the relationship does not increase steadily with the number of missed pills.

Due to the limited number of observations, these results should be interpreted cautiously.

---

## Sensitivity Analysis

Since my dataset contains a relatively small number of observations, I wanted to investigate how sensitive my findings were to individual months and assumptions made during preprocessing.

### 1. Impact of Assumed Bleeding Intensity

I repeated the comparison by including the five months in which bleeding intensity was assumed to be normal.

| Dataset | No Missed Pills | At Least One Missed Pill | Difference |
|---------|----------------:|-------------------------:|-----------:|
| Reported observations only | 25.00% | 40.00% | 15.00 pp |
| Including assumed values | 16.67% | 25.00% | 8.33 pp |

The difference decreased from 15 to 8.33 percentage points when assumed values were included.

This suggests that the magnitude of the observed relationship is sensitive to how uncertain observations are handled.

### 2. Leave-One-Out Sensitivity Analysis

![Sensitivity Analysis](figures/sensitivity.png)

To evaluate the influence of individual observations, I repeated the analysis nine times, excluding one month at a time.

The resulting differences ranged from 0 to 40 percentage points.

- Excluding September 2025 reduced the difference to 0 percentage points.
- Excluding March 2026 reduced the difference to 0 percentage points.
- Excluding December 2025 increased the difference to 40 percentage points.

The direction of the relationship did not reverse, but the difference disappeared in two of the nine comparisons.

These findings highlight the importance of sample size and the influence of individual observations when interpreting personal health data.
