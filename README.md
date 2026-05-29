# Technical Assignment - Web Scraping

This project scrapes country population and GDP data from Worldometer, adds continent information, and saves the combined results to a JSON file.

## Files Included

- `scraping.py` - Python script used to scrape, combine, save, and process the data.
- `countries.json` - Final JSON file containing country, population, GDP, and continent data.

## How To Run

Install the required libraries:

```bash
pip install requests beautifulsoup4 pycountry-convert
```

Run the script:

```bash
python scraping.py
```

## Libraries Used

- `requests`
- `beautifulsoup4`
- `pycountry-convert`

## Data Sources

Population and GDP data are scraped from Worldometer:

- Population: `https://www.worldometers.info/world-population/population-by-country/`
- GDP: `https://www.worldometers.info/gdp/gdp-by-country/`

Continent data is added using the `pycountry-convert` Python library because the Worldometer tables do not include continent information directly.

## Output

Running `scraping.py` creates or updates `countries.json`. Each country entry contains:

- `country`
- `population`
- `gdp`
- `continent`

The script also prints example analysis results, including country attributes, countries grouped by continent, continent totals and averages, top countries by population or GDP, population filters, and high-population/low-GDP results.
