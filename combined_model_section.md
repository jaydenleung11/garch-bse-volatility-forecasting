## Model Specification

This study estimates four volatility models for each index to evaluate whether incorporating asymmetry and fat-tailed distributions improves early-warning performance for black swan events.

The GARCH(1,1) model serves as the baseline specification for capturing volatility clustering:

σ²_t = ω + αε²_{t-1} + βσ²_{t-1}

The persistence parameter (α + β) is of primary interest, as prior research shows that elevated persistence intensifies during crisis periods (Johnson Mary, 2024; Patil et al., 2017). When persistence approaches unity, volatility shocks decay slowly, indicating sustained market stress. Each GARCH specification is estimated with both Normal and Student-t error distributions; the Student-t variant accommodates the fat-tailed return distributions commonly observed in financial data.

Given documented asymmetry in crisis volatility, the EGARCH(1,1) model is also employed (Rajuroy, 2023; Mishra & Mishra, 2024; Bhattacharjee & De, 2022). Gupta (2023) demonstrates that EGARCH captures asymmetric volatility with greater accuracy during black swan events in Asian markets. The EGARCH specification models the logarithm of conditional variance:

ln(σ²_t) = ω + α|z_{t-1}| + γz_{t-1} + βln(σ²_{t-1})

Unlike GARCH, this formulation ensures predicted variance is always positive and includes the asymmetry parameter γ, which captures the leverage effect — the tendency for negative returns to amplify volatility more than positive returns of equal magnitude (Nelson, 1991; Bhattacharjee & De, 2022). Since BSEs are typically associated with sudden and severe negative returns, EGARCH is particularly suited to evaluating whether accounting for this asymmetry improves predictive performance.

In total, four model variants were estimated for each index:

- GARCH(1,1) with Normal errors — baseline symmetric volatility model
- GARCH(1,1) with Student-t errors — symmetric with fat-tail accommodation
- EGARCH(1,1) with Normal errors — asymmetric volatility (leverage effect)
- EGARCH(1,1) with Student-t errors — asymmetry combined with fat-tail modeling

Comparing these specifications allows direct evaluation of whether incorporating asymmetry, fat tails, or both improves early-warning detection of black swan events.
