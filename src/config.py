# -*- coding: utf-8 -*-
import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIFACTS_DIR = os.path.join(BASE_DIR, "artifacts")
DATA_DIR = os.path.join(BASE_DIR, "data")
LOG_DIR = os.path.join(BASE_DIR, "logs")

os.makedirs(LOG_DIR, exist_ok=True)

BEST_DISTRESS_MODEL = os.path.join(ARTIFACTS_DIR, "best_distress_model.pkl")
SCALER_ARTIFACT = os.path.join(ARTIFACTS_DIR, "scaler.pkl")
FEATURE_NAMES_ARTIFACT = os.path.join(ARTIFACTS_DIR, "feature_names.pkl")
THRESHOLD_CONFIG = os.path.join(ARTIFACTS_DIR, "threshold_config.json")
BEST_MODEL_PARAMS = os.path.join(ARTIFACTS_DIR, "best_model_params.json")

# Data files paths
COMPANIES_LIST_FILE = os.path.join(DATA_DIR, "companies_list.json")
FILTERED_COMPANIES_FILE = os.path.join(DATA_DIR, "filtered_companies.json")
RAW_FINANCIALS_FILE = os.path.join(DATA_DIR, "raw", "raw_financials.json")
CLEANED_FINANCIALS_FILE = os.path.join(DATA_DIR, "processed", "cleaned_financials.csv")
FEATURES_FILE = os.path.join(DATA_DIR, "processed", "financial_features.csv")
LABELED_DATA_FILE = os.path.join(DATA_DIR, "processed", "labeled_financial_data.csv")
FINAL_DATASET_FILE = os.path.join(DATA_DIR, "final", "financial_distress_dataset.csv")

# Ensure sub-directories in data exist
for subdir in ["raw", "processed", "final"]:
    os.makedirs(os.path.join(DATA_DIR, subdir), exist_ok=True)

# Settings
START_YEAR = 2018
END_YEAR = 2026
TICKER_GROUP = "ALL"
USE_MOCK = False
