# -*- coding: utf-8 -*-
import argparse
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.utils import initialize_console_setup, logger

initialize_console_setup()
os.environ["PYTHONWARNINGS"] = "ignore"
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

def main():
    parser = argparse.ArgumentParser(description="Finvista Credit Risk Standalone Pipeline")
    parser.add_argument("--pipeline", action="store_true", help="Run step 1-5 data engineering pipeline")
    parser.add_argument("--train", action="store_true", help="Train XGBoost and ensemble models")
    parser.add_argument("--evaluate", action="store_true", help="Run full-market health evaluation")
    parser.add_argument("--contagion", action="store_true", help="Simulate contagion risk via DebtRank")
    
    args = parser.parse_args()
    
    if args.pipeline:
        logger.info("🚀 Running credit risk data pipeline (Step 1-5)...")
        from src.pipeline.credit_pipeline import run_full_pipeline
        run_full_pipeline()
    elif args.train:
        logger.info("⚙️ Running models training & hyperparameter tuning...")
        from src.pipeline.credit_step6_train_model import train_prediction_model
        train_prediction_model()
    elif args.evaluate:
        logger.info("🔍 Evaluating market health...")
        from src.pipeline.credit_step7_evaluate_market import evaluate_market_health
        evaluate_market_health()
    elif args.contagion:
        logger.info("🕸️ Running systemic contagion simulations...")
        from src.pipeline.credit_step8_contagion_model import evaluate_systemic_risk
        evaluate_systemic_risk()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
