import requests
import sqlite3
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "demo.db"
EXPORT_PATH = BASE_DIR / "merged_output.csv"


def fetch_api_data() -> None:
    """Fetch users from a public API and write them to SQLite (table api_users)."""
    print("Fetching API data...")

    url = "https://jsonplaceholder.typicode.com/users"
    # make a get request

    # create dataframe

    # get city from the address column

    # select columns ["id", "name", "email", "city"]
    # rename column id -> user_id

    # connect to sqlite DB

    # write the dataframe into "api_users" table

    # close DB connection

    print("API data saved:", len(df), "rows")


def scrape_quote() -> None:
    """
    Scrape one random quote + author and append to SQLite (table scraped_quotes).
    """
    print("Scraping quote site...")

    url = "https://quotes.toscrape.com/random"
    # make a get request

    # parse the response.text using BeautifulSoup

    # find div with class "quote"

    # get the quote text (span with class "text")

    # get the author name (small with class "autor")

    # strip strings

    # create dataframe from the dict

    # connect to sqlite DB

    # write the dataframe into "scraped_quotes" table

    # close DB connection

    print("Scraped quote:", quote, "—", author)


def merge_and_export() -> None:
    """Read SQLite tables, merge, clean, export to CSV."""
    print("Merging data...")

    # connect to sqlite DB
    conn = sqlite3.connect(DB_PATH)

    # read both tables into dataframes using pandas

    # create dataframe sampling random quotes, number of elements should be equal to users count

    # assign quote column from sampled dataframe into the users dataframe

    # assign quote_author column from sampled dataframe into the users dataframe

    # make email column values lowercase

    # drop duplicates on user_id

    # save the dataframe into a csv file

    # close DB connection

    print("Exported merged CSV ->", EXPORT_PATH)


if __name__ == "__main__":
    fetch_api_data()
    scrape_quote()
    merge_and_export()
