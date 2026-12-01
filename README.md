# Software Quality Engineering (SQE) -- Selenium Automation Labs

## Course Information

  Detail               Information
  -------------------- ------------------------------
  **Course Name**      Software Quality Engineering
  **Course Code**      SEN-317
  **Student Name**     Mohsin Saleheen
  **Student ID**       BSE-24F-631
  **Semester**         5th Semester
  **Section**          SE-5B
  **Lab Instructor**   Hassan Raza

## About This Repository

This repository contains practical lab tasks completed for the
**Software Quality Engineering (SEN-317)** course. It focuses on
learning web browser automation and basic software testing techniques
using **Python and Selenium WebDriver**.

The repository includes five labs that gradually introduce browser
navigation, locating web elements, interacting with web forms, handling
JavaScript alerts and pop-ups, and using waits for dynamic web elements.
Each lab provides hands-on practice with Selenium commands and
automation workflows.

## Tools & Technologies

-   **Python 3** -- Programming language used to write automation
    scripts.
-   **Selenium WebDriver** -- Tool used to automate browser actions and
    test web pages.
-   **Google Chrome** -- Web browser controlled through Selenium.
-   **VS Code / PyCharm** -- Code editors used to write and run Python
    scripts.
-   **Chrome Developer Tools** -- Used to inspect HTML elements and
    their attributes.

## Labs Overview

  -----------------------------------------------------------------------
  Lab                     Topic                   Description
  ----------------------- ----------------------- -----------------------
  **Lab 01**              Launch Browser &        Launch Chrome, open
                          Navigate URLs           websites, read page
                                                  titles and URLs,
                                                  navigate backward and
                                                  forward, refresh pages,
                                                  and close browser
                                                  sessions.

  **Lab 02**              Locating Web Elements   Find web elements using
                                                  ID, Name, Class Name,
                                                  Tag Name, Link Text,
                                                  Partial Link Text, CSS
                                                  Selectors, and XPath.

  **Lab 03**              Interacting with Form   Automate text fields,
                          Elements                type and clear input,
                                                  click checkboxes and
                                                  radio buttons, and
                                                  select dropdown
                                                  options.

  **Lab 04**              Handling Alerts &       Handle JavaScript
                          Pop-ups                 alert, confirmation,
                                                  and prompt dialogs
                                                  using Selenium's Alert
                                                  interface.

  **Lab 05**              Waiting Mechanisms      Use implicit and
                                                  explicit waits to
                                                  handle dynamically
                                                  loaded elements and
                                                  compare their behavior.
  -----------------------------------------------------------------------

## Repository Structure

The repository is organized by lab so that each practical task can be
found easily.

``` text
SQE-Labs/
│
├── Lab-01/
│   └── Python scripts and lab work
│
├── Lab-02/
│   └── Python scripts and lab work
│
├── Lab-03/
│   └── Python scripts and lab work
│
├── Lab-04/
│   └── Python scripts and lab work
│
├── Lab-05/
│   └── Python scripts and lab work
│
└── README.md
```

*Note: Folder and file names in this example are illustrative. Adjust
them to match the actual names used in your repository.*

## Installation & Setup

### 1. Install Python

Download and install Python 3 from
[python.org](https://www.python.org/downloads/).

### 2. Clone the repository

``` bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

``` bash
cd YOUR_REPOSITORY_NAME
```

### 3. Install Selenium

``` bash
python -m pip install -U selenium
```

### 4. Verify Selenium installation

``` bash
python -c "import selenium; print(selenium.__version__)"
```

### 5. Run a Python script

Navigate to the relevant lab folder and run a script:

``` bash
python filename.py
```

Make sure Google Chrome is installed. In a standard Selenium setup,
Selenium Manager normally handles the required browser driver
automatically.

## Practice Websites

The labs use practice websites and pages, including:

-   [Google](https://www.google.com/)
-   [Wikipedia](https://www.wikipedia.org/)
-   [W3Schools HTML
    Forms](https://www.w3schools.com/html/html_forms.asp)
-   [DemoQA Practice Form](https://demoqa.com/automation-practice-form)
-   [DemoQA Alerts](https://demoqa.com/alerts)
-   [DemoQA Dynamic Properties](https://demoqa.com/dynamic-properties)

*Note: Website layouts, element attributes, and expected outputs may
change over time.*

## Conclusion

These labs provided practical experience with the fundamentals of web
automation using Python and Selenium WebDriver. By completing the
exercises, I practised controlling a browser, identifying web elements,
interacting with forms, handling JavaScript dialogs, and managing
dynamic content through wait mechanisms.

This repository represents my learning and practical work for the
**Software Quality Engineering (SEN-317)** course.
---------------------------------------------------------------

**Submitted To:** Hassan Raza
