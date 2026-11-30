# EXTRA! EXTRA!: Global Analysis of Sentiment and Bias in News Headlines

**Authors:** Ellie Byrd, Erin Brzusek, Jeffrey Pinarchick, and Munashe Mhlanga

## Overview

This project examines whether headline sentiment and linguistic bias differ across countries and over time. The analysis focuses on the United States and six international comparison countries: Argentina, Canada, China, India, Italy, and Russia.

The central research questions are:

- Do U.S. headlines exhibit greater sentiment variance than headlines from other countries?
- Are U.S. headlines more linguistically biased than headlines from other regions?
- How are sentiment and bias associated within headlines?
- How do these relationships vary across countries and news categories?
- What historical and future trends are visible in U.S. sentiment and bias?

The team produced a written report and a slide presentation:

- [Final project report](docs/5100%20Final%20Project%20Report.pdf)
- [Project presentation](docs/DSAN5100%20Final%20Project%20Slides.pdf)

## Data and Methods

### Source

The primary source is the [Babel Briefings dataset](https://huggingface.co/datasets/felixludos/babel-briefings), based on news headlines collected through NewsAPI. The source dataset contains more than 4 million headlines from 54 locations, primarily from 2020 and 2021. Headlines originally written in languages other than English were translated by the original dataset authors.

### Processing pipeline

1. Download and split the source data into Parquet chunks.
2. Clean headline text and retain publication date, country, source, and topic-category fields.
3. Calculate VADER compound sentiment scores and classify headlines as negative, neutral, or positive.
4. Apply the pretrained DBias/DistilBERT classifier to headlines from the seven analysis countries.
5. Explore distributions, cross-country differences, categories, and temporal trends.
6. Test hypotheses and fit time-series models.

This repository uses VADER for rule-based sentiment scoring and a pretrained DBias classifier for linguistic bias classification. Bias in this study refers to discriminatory or prejudiced language, not statistical bias or a left/right political-ideology label.

### Repository guide

| Path | Purpose |
|---|---|
| `data_collection.py` | Downloads Babel Briefings and writes source data as Parquet chunks |
| `data_cleaning.ipynb` | Cleans the downloaded headline data |
| `data_sentiment.ipynb` | Calculates VADER sentiment scores and categories |
| `data_bias.ipynb` | Applies the pretrained DBias classifier to selected countries |
| `eda.ipynb` | Exploratory data analysis and visualizations |
| `hypothesis_testing/` | Quarto sources and rendered HTML for hypothesis tests |
| `time_series/` | Quarto sources and rendered HTML for trend and forecasting analysis |
| `data/` | Intermediate and final data artifacts used by the analyses |
| `docs/` | Final written report and presentation |

## Key Findings

- Headline sentiment differs significantly across the seven countries examined.
- Article category is associated with compound sentiment.
- Country and news category show meaningful differences in headline tone and bias.
- Time-series work examines daily and monthly trends and compares candidate forecasting models.

The complete methodology, test results, visualizations, and conclusions are in the [final report](docs/5100%20Final%20Project%20Report.pdf).

## Running the Analysis

The notebooks and Quarto documents assume the repository root is the working directory and expect the processed files under `data/`.

The Python workflow uses packages including:

- `datasets`
- `pandas`
- `pyarrow`
- `vaderSentiment`
- `Dbias`
- `numpy`
- `plotly`
- `seaborn`
- `matplotlib`

The R workflow uses packages including `arrow`, `dplyr`, `ggplot2`, `tidyverse`, `lubridate`, `plotly`, `zoo`, `forecast`, `imputeTS`, `tseries`, `patchwork`, `astsa`, `effectsize`, `reshape2`, and `Kendall`.