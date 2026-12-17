# EMAT-v3: NSE-20 Forecasting Diagnostics

## Research Overview

This repository supports the study of the
Explainable Multi-head Attention Transformer
version 3 (EMAT-v3) for next-day stock log-return
forecasting.

The study examines forecasting behaviour beyond
conventional prediction-error metrics through
controlled architectural comparisons, forecast
dispersion, calibration, volatility-regime analysis
and direct model-level explainability.

## Dataset

The study uses daily historical data from 20
NSE-listed stocks covering 2016 to 2025.

The original dataset was obtained through Yahoo
Finance. Dataset corrections and associated
experimental assessments are documented in the
research records.

- Forecast target: Next-day log return
- Corrected test observations: 9,820
- Correction-unexposed observations: 9,231

Data redistribution permissions and dataset access
instructions are subject to final review.

## Model Configurations

Four controlled model configurations were evaluated:

- A0: Full EMAT-v3
- A1: Mean pooling
- A2: No feature gate
- A3: Ordinary MSE loss

## Training Seeds

Primary cohort:

- 42
- 123
- 2026

Additional sensitivity cohort:

- 31415
- 27182

A total of 20 controlled trained model checkpoints
were retained.

The primary and additional seed cohorts are
distinguished in the corresponding analyses.

## Experimental Assessment

The experimental evaluation includes:

- Conventional forecasting performance
- Forecast dispersion
- Forecast calibration and linear resolution
- Architectural component comparisons
- Volatility-regime analysis
- Statistical inference and sensitivity analysis
- Integrated Gradients
- Grouped input perturbation
- Explainability robustness assessment

## Source Code

Notebook R contains the original experimental
workflow.

An output-free copy preserves the original source
code while removing saved execution outputs.

The original workflow depends on Google Colab,
Google Drive, stored checkpoints and intermediate
experimental resources.

## Environment Setup

See requirements.txt for identified Python package
dependencies and ENVIRONMENT.md for the recorded
experimental environment.

## Reproducibility Status

The selected experimental resources have been
verified against their recorded SHA-256 fingerprints.

The output-free notebook has not yet been verified
through independent end-to-end execution.

Additional dataset access instructions, resource
mapping and portability preparation are required
before claiming complete independent reproducibility.

## Research Scope

This repository concerns only the original NSE-20
study. NSE-50 experiments and Notebook Q are excluded.

## Repository Status

Private preparation and resource verification stage.

Public release is subject to completion of the
resource-sharing and data availability review.
