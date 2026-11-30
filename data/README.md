# Data

This folder contains generated intermediate data and analysis-ready final datasets. The original headline source can be downloaded with `data_collection.py`.

## Processing stages

| Files | Stage | Description |
|---|---|---|
| `raw/original_data_*.parquet` | Raw split | Source headlines split into seven Parquet chunks |
| `processed/cleaned_data_*.parquet` | Cleaning | Headline text and publication metadata cleaned for analysis |
| `processed/sentiment_data_*.parquet` | Sentiment | Cleaned headlines with VADER scores and sentiment categories |
| `processed/*_data.parquet` | Country subsets | Records grouped for the seven analysis countries |
| `final/*_data_final.parquet` | Final analysis | Country data with DBias classifications and bias scores |

## Supplementary files

- `supplementary/United-States-Covid-Vac.csv`: United States COVID-19 vaccination data used in supplemental time-series work.
- `supplementary/Tukey_HSD_p_values.txt`: Exported pairwise Tukey HSD p-values from hypothesis testing.

## Sources and limitations

- **Headlines:** [Babel Briefings](https://huggingface.co/datasets/felixludos/babel-briefings)
- **Sentiment:** VADER compound scores
- **Bias:** Pretrained DBias/DistilBERT classifications
- **Vaccination data:** Our World in Data

Original languages were translated before analysis, so translation artifacts may affect some results. The bias model assigns a linguistic classification; it does not establish author intent or political affiliation.
