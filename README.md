# Menstrual Cycle and Oral Contraceptive Use

I am a student at Sabancı University, and this is my DSA210 term project.

This project explores the relationship between oral contraceptive use and menstrual bleeding patterns using my personal records collected over a 16-month period, from August 2025 to November 2026. The main focus is on the relationship between missed contraceptive pills and menstrual flow intensity.

## Contents

- [Motivation](#motivation)
- [Project Goal](#project-goal)
- [Research Question](#research-question)
- [Working Hypothesis](#working-hypothesis)
- [Data Sources and Preprocessing](#data-sources-and-preprocessing)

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
