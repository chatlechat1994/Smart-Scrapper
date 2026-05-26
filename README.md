# Smart-Scrapper

A robust Python-based web extraction tool designed for automated data gathering and validation. 

## Overview
Smart-Scrapper demonstrates a modular approach to web scraping by separating network logic, data parsing, and file exportation. The system targets e-commerce data to provide structured CSV outputs for further analysis.

## Core Features
- **Modular Architecture:** Separates concerns between data retrieval (`scraper.py`) and execution flow (`app.py`).
- **Data Sanitization:** Implements logic to clean raw HTML strings into valid numeric formats.
- **Error Handling:** Utilizes comprehensive exception handling to manage network timeouts and malformed HTML.
- **Export Capabilities:** Automated CSV generation using Python's native file-handling libraries.

## Installation
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`.
3. Execute the script: `python app.py`.