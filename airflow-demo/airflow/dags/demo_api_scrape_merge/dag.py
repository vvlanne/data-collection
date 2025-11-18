from datetime import datetime
from pathlib import Path
import sys

from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

# Ensure this directory is on sys.path so we can import pipeline.py
FILE_DIR = Path(__file__).resolve().parent
if str(FILE_DIR) not in sys.path:
    sys.path.append(str(FILE_DIR))

from pipeline import fetch_api_data, scrape_quote, merge_and_export


