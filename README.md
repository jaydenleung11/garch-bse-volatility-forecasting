# GARCH Models Forecast BSEs Using Volatility Clustering of the S&P / NIFTY 500

AP Research project: **"Analyzing S&P–NIFTY Volatility Clustering During Black Swan Events."**

> **Research question:** To what extent can GARCH-family models accurately forecast black swan events (BSEs) using volatility clustering?

## Headline results

| Index | Best model | Lead window | Events caught | Recall | Precision | F1 | Avg lead time | False alarms/yr |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SPX | `egarch_normal` | 20 d | 11 / 14 | 79% | 25.0% | 0.379 | 9.8 d | 3.1 |
| NIFTY | `garch_normal` | 20 d | 6 / 10 | 60% | 13.0% | 0.214 | 12.2 d | 3.9 |

**Findings**

1. EGARCH outperforms GARCH on the S&P 500 because its leverage term (γ < 0) amplifies volatility after negative returns — the regime that dominates during crises.
2. Rolling adaptive thresholds are essential. Fixed thresholds caused GARCH to miss every event and EGARCH to signal almost constantly.
3. Persistence filtering (≥ 2 consecutive high-volatility days) cuts false alarms while preserving useful 5–20 day lead times.
4. Volatility clustering gives moderate early warning of black swan events, but is not a precise standalone predictor.
5. Fitted volatility correlates strongly with VIX (ρ ≈ 0.89), confirming the models track real market dynamics.

**Conclusion.** Persistent high volatility provides useful but imperfect early warning of black swan events. EGARCH is the stronger model due to its asymmetric response to negative returns, and the approach is best used as one component of a broader risk management framework.

**Limitations.** A small number of test events limits statistical power; fixed training parameters may degrade over long test periods; results depend on the chosen BSE definition and thresholds; and GARCH models react to volatility patterns rather than underlying causes.

## Contents

| Path | Description |
| --- | --- |
| `AP Research Academic Paper Final.docx` / `.pdf` | Final paper |
| `Analyzing S&P-NIFTY Volatility Clustering During Black Swan Events.docx` | Working manuscript, plus a `(Navigable)` variant with document navigation and a `(FIGURES)` variant |
| `AP RESEARCH PRESENTATION FINAL.pptx` | Final presentation (`(v1)` and `(v2)` drafts also included) |
| `Output Results/` | All generated tables (CSV) and charts (PNG) — backtests, event windows, diagnostics, model fits |
| `GARCH_VOL_PRED_v2` – `v4.pdf`, `GARCH(1,1)_VOL_PRED.pdf` | Successive analysis runs, newest is `v4` |
| `4-step forecasting flowchart diagram.png` | Methodology flowchart |
| `Sources/` | Reference literature on GARCH/EGARCH modeling, volatility spillover, and crisis-period market behaviour |
| `combined_model_section.md` | Draft prose for the model section |
| `update_conclusion.py` | Helper script used to patch the conclusion section of the manuscript |

### Key output tables

- `Final Answer to Research Question.csv` — consolidated answer, findings, conclusion, and limitations
- `Best Model Per Index (Highest F1).csv` — winning configuration per index
- `Backtesting Results - All Configurations.csv` — full sweep across models and lead windows
- `GARCH vs EGARCH Head-to-Head.csv` — direct model comparison
- `Black Swan Events - All (Drawdowns).csv` / `Top 10 Drawdowns.csv` — the event set
- `Model Fitting Results (AIC BIC LogLik Persistence).csv` — fit diagnostics
- `Preliminary Diagnostics (ADF and ARCH LM Tests).csv` — stationarity and ARCH-effect tests
- `Robustness Check - 3-Day Persistence.csv` — sensitivity to the persistence filter

## Method

1. Compute daily log returns for the S&P 500 and NIFTY 500, and test for stationarity (ADF) and ARCH effects (ARCH-LM).
2. Define black swan events from drawdown magnitude, and split into train/test periods.
3. Fit GARCH(1,1) and EGARCH variants under normal and fat-tailed innovations.
4. Flag a warning regime when forecast volatility exceeds a rolling adaptive threshold for ≥ 2 consecutive days, then score recall, precision, F1, lead time, and false-alarm rate against the event set.

## Notes

`Sources/` contains third-party academic papers retained for reference. They remain the property of their respective copyright holders and are not licensed for redistribution.

## Author

Jayden Leung
