# Automation with Playwright - 10 Projects

This repository contains 10 automation projects implemented using Python and Playwright. These projects cover various aspects of web automation, from simple search to complex network interception and visual regression.

## Prerequisites

Before running the projects, ensure you have Python installed. Then, follow these steps to set up the environment:

1. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Playwright Browsers:**
   ```bash
   playwright install
   ```

## How to Run

### Run All Projects Sequentially
You can run all scripts across all projects using the provided batch file:
```bash
runall.bat
```
*Note: This will execute every `.py` file found in the `project1` to `project10` directories.*

### Run Individual Projects
To run a specific project, navigate to its directory and run the Python script.

| Project | Description | Script(s) |
| :--- | :--- | :--- |
| **Project 1** | Google Search Automation | `project1/GoogleSearchAutomation.py` |
| **Project 2** | Login Automation | `project2/LoginAutomation.py` |
| **Project 3** | Web & Flipkart Scraping | `project3/flipkartScrape.py`, `project3/WebScraper.py` |
| **Project 4** | PDF Generation | `project4/fullPagePdfGenrator.py` |
| **Project 5** | Form Automation | `project5/formAutomation.py` |
| **Project 6** | Network Interceptor | `project6/networkInterceptor.py` |
| **Project 7** | Parallel Browsing | `project7/parallelBrowser.py` |
| **Project 8** | Visual Regression | `project8/inspect_playwright.py`, `project8/visual_regression.py` |
| **Project 9** | Geolocation Spoofer | `project9/geoloactionSpoofer.py` |
| **Project 10** | Async Multi-site Monitor | `project10/asyncmultisiteMonitor.py` |

#### Example: Running Project 1
```bash
cd project1
python GoogleSearchAutomation.py
```

#### Running Pytest-based Projects
Some projects (like Project 7 and 8) might be designed to run with `pytest`:
```bash
pytest project7/parallelBrowser.py
```

## Directory Structure
- `project1/` to `project10/`: Individual project folders containing source code and outputs (screenshots, CSVs, PDFs).
- `requirements.txt`: Python dependencies.
- `runall.bat`: Batch script to run all projects.
- `Python_Playwright_10_Projects.docx`: Project documentation/requirements.
