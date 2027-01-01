# Oral contraceptive use and bleeding patterns

**DSA210 · Sabancı University · August 2025 – November 2026**

## Research question

**How did my bleeding patterns vary in intensity and regularity with missed pills and a break in oral contraceptive use?**

I tracked 13 bleeding episodes over 16 months. Two things stood out in my records. My flow sometimes changed even when I took every scheduled dose, and the longest gap between episodes spanned a break from the pill. I wanted to understand how much these observations could tell me about my own patterns.

[Data and methods](#data-and-methods) · [Intensity](#flow-intensity) · [Regularity](#bleeding-regularity) · [Conclusions](#conclusions-and-limitations) · [Python notebook](data_visualization.ipynb)

## A Rhythm in Rings

![Sixteen monthly rings showing bleeding days, flow ratings, missed doses and the two-month pill break](figures/rhythm.gif)

The two turquoise rings fall within the longest gap between bleeding starts. Stars count missed doses by month. Each episode has one flow rating, so its colour carries across days, including when it crosses into another month.

[View the still image](figures/rhythm.png) · [Recreate the animation](rhythm.py) with Python, Pillow and DejaVu fonts from the repository root.

## Data and methods

I organized my personal Google Sheets records into three tables. I used **months** to compare flow intensity and **intervals between bleeding starts** to describe regularity.

| Records | How I used them |
|---|---|
| [Pill use](data/pill_use.csv) | I counted missed doses in 14 months of use. June and July 2026 were months off the pill, so I left the dose counts blank. |
| [Flow intensity](data/flow_intensity.csv) | I assigned episodes to their start month. January 2026 had two episodes, so I kept the reported rating over the assumed one and counted the month once. |
| [Bleeding dates](data/periods.csv) | I measured days between consecutive starts. For duration I included both endpoints and excluded two uncertain end dates. |

### Descriptive statistics

| Measure | Observations | Mean | Median | Standard deviation | Range |
|---|---:|---:|---:|---:|---:|
| Missed doses per month of use | 14 | 0.79 | 1 | 0.80 | 0–2 |
| Days between bleeding starts | 12 | 36.75 | 33 | 15.09 | 20–72 |
| Bleeding duration in days | 11 | 4.73 | 5 | 0.65 | 3–5 |

[Full table with quartiles](descriptive_statistics.csv)

![Missed doses each month, with June and July marked off the pill](figures/missed.png)

## Flow intensity

My original hypothesis was that very light or absent bleeding would be more common in months when I missed at least one dose. Of the 14 months of pill use, nine had directly reported flow ratings. I used these nine months for the main comparison.

![Five of nine reported ratings were heavy](figures/flow.png)

| Missed doses | No bleeding | Very light | Normal | Heavy | Very light or absent |
|---|---:|---:|---:|---:|---:|
| 0 | 1 | 0 | 1 | 2 | 1/4 (25%) |
| 1 | 0 | 0 | 0 | 2 | 0/2 (0%) |
| 2 | 1 | 1 | 0 | 1 | 2/3 (66.7%) |

**The combined rate was 40% with missed doses and 25% with none.** Both cases in the missed-dose group occurred when I missed two pills. In the two reported months with one missed dose, flow was heavy. The percentages did not rise steadily with dose count.

![Comparison using reported ratings alone and including assumed ratings](figures/comparison.png)

### Hypothesis test and sensitivity

I used a one-sided Fisher’s exact test for the original directional hypothesis. The null model assumes equal probabilities of very light or absent bleeding. The comparison of 2/5 against 1/4 gave **p = 0.5952**. At the 5% threshold, the evidence was insufficient to reject equal probabilities. This test covers intensity only.

Including five assumed normal ratings reduced the difference from 15 to 8.3 percentage points (2/8 versus 1/6). I also repeated the main comparison nine times, leaving out one month each time. The gap ranged from 0 to 40 points. Omitting either September 2025 or March 2026 erased it.

![Change in the percentage-point gap when each month is omitted](figures/sensitivity.png)

## Bleeding regularity

I used the spread of intervals between bleeding starts as a measure of regularity. I classified each interval using every calendar month it touched. Monthly records cannot establish the exact days I stopped or restarted the pill.

| Monthly pill records across each interval | Intervals | Median | Range |
|---|---:|---:|---:|
| Use recorded in every month | 11 | 32 days | 20–60 days |
| Spanned the break | 1 | 72 days | One observation |
| Entirely within months off the pill | 0 | — | — |

![The longest interval ended on August 5, 2026](figures/intervals.png)

**The 72-day gap ran from May 25 to August 5, 2026.** It includes time on either side of the break. I recorded no bleeding in both months off the pill and in 2 of 14 months of use. The two months off the pill belong to a single gap, so I cannot estimate how much intervals varied off the pill. A separate 60-day gap also occurred across months with recorded use.

Duration was more consistent than spacing. Nine of the 11 episodes with reported end dates lasted five days. Including the two estimated durations leaves the median at five days.

![Bleeding duration with uncertain end dates marked by orange diamonds](figures/duration.png)

## Conclusions and limitations

My records show a higher proportion of very light or absent bleeding in months with missed doses, but that difference was sensitive to individual months. The longest interval overlapped my only break from the pill. I cannot conclude that missing pills changed my flow or that taking the pill made bleeding more regular.

All observations come from one person. Consecutive months may be related, which limits the interpretation of the exact test. Monthly counts also cannot show whether a missed dose came before a change in flow. For future tracking, I would record dose dates, pack start and stop dates, and daily flow ratings consistently.

## Reproducing the analysis

Open [data_visualization.ipynb](data_visualization.ipynb) for the calculations and six figures. Run the cells in order from the repository root with Python 3, pandas, Matplotlib and SciPy. The shorter [analysis.py](analysis.py) reproduces the original grouped flow comparison.
