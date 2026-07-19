# Real Estate Valuation Tool

A Django web application that predicts real estate prices in Tehran using a trained machine learning model.

## Overview

Users enter property details — area, rooms, neighborhood, and amenities — through a web interface, which sends the data to a Django REST Framework API. The API runs the input through a trained regression model and returns a live price estimate in Toman.

## Tech Stack

- **Backend:** Django, Django REST Framework
- **Frontend:** HTML, CSS, JavaScript, Tailwind CSS
- **ML:** scikit-learn, pandas, numpy, joblib
- **Database:** SQLite (dev)
- **Package manager:** [uv](https://docs.astral.sh/uv/)

## Getting Started

```bash
git clone https://github.com/imnotnima/Real-Estate-Valuation-Tool.git
cd Real-Estate-Valuation-Tool/backend
uv sync
uv run manage.py migrate
uv run manage.py runserver
```

No `.env` setup needed for local development — a default `SECRET_KEY` is already configured.

## Data & Model Training

Data was cleaned in `notebooks/Data.ipynb` (duplicate/missing-value removal, outlier handling, and encoding) before training in `notebooks/Train_Model.ipynb`. Linear Regression, Random Forest, and Gradient Boosting were compared as baselines; Random Forest — required by the project spec — was then tuned via cross-validation and grid search. The final model is saved to `models/house_model.pkl` and loaded directly by the backend at request time — no retraining needed to run the app.

**Note:** the dataset predates recent market shifts, so predictions run substantially below current asking prices.
