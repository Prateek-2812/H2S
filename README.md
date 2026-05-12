# AmbitionBox Web Scraper Project

## About the Project
This project is a Python script I made to scrape company data from AmbitionBox. It gets information like company names, ratings, and industries for 50 companies and saves them into a CSV file.

## How it works (My Approach)
1.  **Getting the Links**: I first visited the AmbitionBox listing page and used `BeautifulSoup` to find the names and create the links for the first 50 companies.
2.  **Scraping Details**: I used a `for` loop to visit each company's link. I found that AmbitionBox has a hidden JSON tag called `__NEXT_DATA__` which contains all the details. I parsed this JSON to get the ratings and description.
3.  **Cleaning the Data**: I used some basic `re.sub` to clean up the HTML tags and fixed some common issues like the "&" symbol in descriptions.
4.  **Saving to CSV**: Finally, I used the `csv` module to save everything into a file called `ambitionbox_companies.csv`.

## Files in the project
*   `scraper.py`: The main code to scrape the data.
*   `analyze.py`: A small script to show some basic stats from the CSV.
*   `requirements.txt`: The libraries needed (requests and beautifulsoup4).
*   `ambitionbox_companies.csv`: The output data.

## How to run
1.  Install requirements: `pip install -r requirements.txt`
2.  Run the scraper: `python scraper.py`
3.  (Optional) Run analysis: `python analyze.py`

**By: Priyesh Singh**
