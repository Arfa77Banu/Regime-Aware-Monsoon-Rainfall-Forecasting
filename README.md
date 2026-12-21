# Regime-Aware AI Post-Processing of Monsoon Rainfall Forecasts

## Project Overview

This project aims to develop an AI-powered system that improves existing numerical weather prediction (NWP) monsoon rainfall forecasts through weather-regime-aware machine learning post-processing.

The system will identify different weather patterns, estimate forecast errors, apply corrections, classify rainfall intensity, and display results through an interactive web dashboard.

**Important:** This project focuses on correcting existing forecasts, not simply predicting rainfall from historical observations.

## Objectives

- Collect and integrate historical rainfall observations and NWP forecasts.
- Identify different weather regimes using clustering techniques.
- Develop machine learning models to estimate rainfall forecast errors.
- Apply regime-aware corrections to existing rainfall forecasts.
- Classify rainfall intensity and assess rainfall risk.
- Evaluate corrected forecasts against original forecasts.
- Develop an interactive dashboard for visualization.

## Project Scope

- **Geographical coverage:** Entire India
- **Spatial resolution:** 0.25° × 0.25°
- **Study period:** 2020–2024 for the initial observation dataset
- **Season:** Southwest Monsoon (June–September)
- **Forecast variable:** Rainfall

## Technology Stack

| Category             | Technologies                     |
| -------------------- | -------------------------------- |
| Programming          | Python                           |
| Data Processing      | Pandas, NumPy, Xarray            |
| Scientific Computing | SciPy, NetCDF4                   |
| Machine Learning     | Scikit-learn                     |
| Models               | K-Means, Random Forest           |
| Backend              | Flask                            |
| Frontend             | HTML, CSS, JavaScript, Bootstrap |
| Visualization        | Plotly, Folium                   |
| Database             | PostgreSQL                       |
| Development          | VS Code, Git, GitHub             |

## Dataset Sources

### IMD Gridded Rainfall Data

- Source: India Meteorological Department (IMD)
- Resolution: 0.25° × 0.25°
- Format: NetCDF
- Years collected: 2020–2024
- Variable: Daily rainfall (mm)

### NWP Forecast Data

Historical numerical weather prediction forecasts are required for forecast-error estimation and model training.

ECMWF TIGGE is being investigated as a potential source. Its data availability and access requirements must be verified before integration.

## Project Modules

1. Weather Data Collection and Integration
2. Data Preprocessing and Feature Engineering
3. Weather Regime Identification
4. AI-Based Rainfall Forecast Analysis
5. Regime-Aware AI Post-Processing
6. Rainfall Prediction and Risk Classification
7. Forecast Performance Evaluation
8. Interactive Dashboard and Visualization

## Current Progress

- [x] Python virtual environment created.
- [x] Required Python libraries installed.
- [x] IMD rainfall data collected for 2020–2024.
- [x] Annual rainfall datasets combined.
- [x] Data quality and missing-value analysis completed.
- [x] June–September monsoon data extracted.
- [x] Compact monsoon observation dataset created.
- [x] Initial preprocessing scripts uploaded to GitHub.
- [ ] Historical NWP forecast data integration.
- [ ] Weather regime identification.
- [ ] Machine learning model development.
- [ ] Forecast post-processing and evaluation.
- [ ] Interactive dashboard development.

## Research Methodology

The proposed workflow is:

1. Collect historical NWP forecasts and corresponding rainfall observations.
2. Align forecast and observation data by issue date, valid date, lead time, accumulation period, and grid location.
3. Preprocess the matched data and engineer relevant features.
4. Identify weather regimes using clustering.
5. Train a machine learning model to estimate forecast errors.
6. Correct the original forecasts using the estimated errors.
7. Evaluate the original and corrected forecasts using appropriate performance metrics.

## Evaluation Metrics

The planned evaluation includes:

- Mean Absolute Error (MAE)
- Root Mean Square Error (RMSE)
- Rainfall event detection metrics
- Comparison between original and corrected forecasts

No improvement in forecast accuracy will be claimed until supported by experimental results.

## Repository Structure

```text
REGIME/
├── dataset/
│   ├── raw/
│   └── processed/
├── src/
├── models/
├── notebooks/
├── dashboard/
│   ├── templates/
│   └── static/
├── database/
├── reports/
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Arfa77Banu/Regime-Aware-Monsoon-Rainfall-Forecasting.git
```

Move into the project directory:

```bash
cd Regime-Aware-Monsoon-Rainfall-Forecasting
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows CMD:

```cmd
venv\Scripts\activate.bat
```

Install dependencies:

```bash
pip install -r requirements.txt
```

**Note:** The raw and processed NetCDF datasets are not included in this repository. They must be obtained separately.

## Project Status

**Current Stage:** Data Collection and Preprocessing

This project is under development. Machine learning development and forecast correction will begin after suitable historical NWP forecast data has been collected and matched with observations.
