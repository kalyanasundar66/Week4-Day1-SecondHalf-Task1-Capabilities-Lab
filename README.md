# Week 4 -- Day 1 -- Task 1: Capabilities Lab

## Project Overview

This project explores five important capabilities of Large Language
Models (LLMs) using the **Google Gemini API**.

The objective is to evaluate how effectively an LLM performs
summarisation, text classification, information extraction, translation,
and code generation using a real-world customer support message.

Each task is evaluated based on correctness, execution time, token
usage, and improvement suggestions.

## Submission Files

The following files contain the main deliverables for trainer review:

  ------------------------------------------------------------------------------------------
  File                                                   Description
  ------------------------------------------------------ -----------------------------------
  [capabilities_results.csv](capabilities_results.csv)   Complete submission table
                                                         containing each task, prompt, model
                                                         answer, correctness rating, token
                                                         usage, execution time, and
                                                         improvement suggestion.

  [capabilities_report.md](capabilities_report.md)       Detailed evaluation report with
                                                         task results, token usage,
                                                         execution times, and best/worst
                                                         task explanations.

  [main.py](main.py)                                     Python implementation of the five
                                                         Gemini capability evaluations.

  [test_api.py](test_api.py)                             Script to test the Gemini API
                                                         connection.
  ------------------------------------------------------------------------------------------

### Task-wise Submission Summary

  ------------------------------------------------------------------------
  Task                            Correctness Rating Prompt and Answer
  --------------------- ---------------------------- ---------------------
  Summarisation                                  4/5 Included in the CSV
                                                     results and detailed
                                                     report

  Classification                                 5/5 Included in the CSV
                                                     results and detailed
                                                     report

  Information                                    5/5 Included in the CSV
  Extraction                                         results and detailed
                                                     report

  Translation                                    5/5 Included in the CSV
                                                     results and detailed
                                                     report

  Code Generation                                5/5 Included in the CSV
                                                     results and detailed
                                                     report
  ------------------------------------------------------------------------

**Average Correctness Score: 4.8/5 (96%)**

## Technologies Used

-   Python
-   Google Gemini API
-   Google GenAI SDK (`google-genai`)
-   python-dotenv
-   CSV
-   Markdown

## Project Structure

``` text
Capabilities Lab/
│
├── main.py
├── test_api.py
├── requirements.txt
├── .env
├── .gitignore
│
├── capabilities_results.csv
├── capabilities_report.md
│
└── README.md
```

**Note:** The `.env` file contains the Gemini API key and should never
be uploaded to GitHub.

## LLM Capabilities Evaluated

The project evaluates five capabilities using a customer support message
concerning a delayed laptop delivery.

  -----------------------------------------------------------------------
  No.                     Capability              Evaluation
  ----------------------- ----------------------- -----------------------
  1                       Summarisation           Summarises the
                                                  customer's issue and
                                                  important order
                                                  details.

  2                       Classification          Identifies the support
                                                  ticket category and
                                                  priority.

  3                       Information Extraction  Extracts customer and
                                                  order information in
                                                  JSON format.

  4                       Translation             Translates the customer
                                                  message into Tamil.

  5                       Code Generation         Generates Python code
                                                  for support ticket
                                                  priority
                                                  classification.
  -----------------------------------------------------------------------

## Sample Input

The sample customer support message contains the following information:

-   Customer: Arun Kumar
-   Order Number: ORD1025
-   Product: Laptop
-   Order Date: 10 December 2026
-   Expected Delivery: 14 December
-   Issue: Laptop not received despite the expected delivery date.
-   Previous Support Contacts: Two attempts without a proper response.
-   Customer Requirement: Urgent delivery resolution for office work.

## Evaluation Results

The following results were obtained from the completed Gemini API
execution.

### 1. Correctness Ratings

  Task                       Rating
  ------------------------ --------
  Summarisation                 4/5
  Classification                5/5
  Information Extraction        5/5
  Translation                   5/5
  Code Generation               5/5

**Average Correctness Score: 4.8/5 (96%)**

### 2. Token Usage

  ----------------------------------------------------------------------------
  Task               Input Tokens  Output Tokens     Calculated         Gemini
                                                          Total Reported Total
  ---------------- -------------- -------------- -------------- --------------
  Summarisation               150             99            249            758

  Classification              155            100            255            652

  Information                 168            123            291            889
  Extraction                                                    

  Translation                 158            136            294          1,282

  Code Generation             200            492            692          1,314

  **Total**               **831**        **950**      **1,781**      **4,895**
  ----------------------------------------------------------------------------

**Token calculation:**

Calculated Total Tokens = Input Tokens + Output Tokens.

Gemini Reported Total Tokens are recorded separately from the API usage
metadata. The two figures may differ because the provider can account
for additional token categories.

### 3. Execution Time

  Task                           Execution Time
  ------------------------ --------------------
  Summarisation                   74.92 seconds
  Classification                 124.35 seconds
  Information Extraction         333.36 seconds
  Translation                    103.56 seconds
  Code Generation                110.58 seconds
  **Total**                  **746.77 seconds**

Total execution time: approximately **12 minutes and 27 seconds**.

Execution time measures the API call duration, including any retry
delays.

## Best Performing Task: Classification

**Rating: 5/5**

1.  The model performed best in classification because it correctly
    identified the customer's issue as a delayed delivery.
2.  It assigned High priority based on repeated support contacts and the
    urgent need for the laptop.
3.  The explanation clearly described the business impact and the missed
    delivery date.
4.  The classification was accurate, relevant, and useful for customer
    support ticket management.

## Lowest Rated Task: Summarisation

**Rating: 4/5**

1.  Summarisation received the lowest rating because some details could
    be presented more clearly.
2.  The summary correctly identified the customer's issue and important
    order information.
3.  However, the customer's repeated attempts to contact support could
    be highlighted more strongly.
4.  A more concise summary with all critical details would improve its
    usefulness.

## Evaluation and Observations

-   Gemini successfully completed all five LLM capability tasks.
-   Classification accurately identified the delayed delivery category
    and assigned High priority.
-   Information extraction returned structured customer and order
    information in JSON format.
-   Tamil translation communicated the main customer message.
-   Code generation produced a Python keyword-based ticket priority
    classifier.
-   Code generation produced the largest output token count among the
    five tasks.
-   Information extraction had the longest execution time in this run.
-   The average correctness score was 4.8 out of 5.

### API Error Handling

During execution, Gemini temporarily returned a `503 UNAVAILABLE`
response because of high server demand.

Retry handling was implemented for temporary API errors, with increasing
wait intervals of 5, 10, and 20 seconds.

The program successfully retried temporary failures and completed all
five tasks.

## Features Implemented

-   Google Gemini API integration.
-   Environment variable management using `.env`.
-   Five different LLM capability evaluations.
-   Prompt and response collection.
-   User-based correctness ratings from 1 to 5.
-   Improvement suggestions for each task.
-   API execution time measurement.
-   Input and output token tracking.
-   Calculated and Gemini-reported token totals.
-   Automatic retry for temporary API errors.
-   Incremental CSV checkpoint saving.
-   Automatic Markdown evaluation report generation.

## How to Run the Project

### 1. Clone the repository

``` bash
git clone https://github.com/kalyanasundar66/Week4-Day1-SecondHalf-Task1-Capabilities-Lab.git
```

### 2. Navigate to the project directory

``` bash
cd Week4-Day1-SecondHalf-Task1-Capabilities-Lab
```

### 3. Create a virtual environment

``` bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

``` powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

``` bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project root:

``` env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
```

Replace the placeholder with your own Gemini API key.

Do not commit or share your API key.

### 7. Test the API connection

``` bash
python test_api.py
```

### 8. Run the evaluation

``` bash
python main.py
```

The application executes all five tasks, displays the model responses,
collects correctness ratings and improvement suggestions, and generates
evaluation reports.

### 9. Validate Python syntax

``` bash
python -m py_compile main.py
```

## Generated Output Files

### capabilities_results.csv

Stores the evaluation results in tabular format, including:

-   Task name
-   Prompt
-   Model answer
-   Correctness rating
-   Input tokens
-   Output tokens
-   Calculated total tokens
-   Gemini reported total tokens
-   Execution time
-   Improvement suggestion

### capabilities_report.md

Contains the detailed evaluation report, including task ratings, token
usage, execution times, and best/worst task analysis.

## Learning Outcomes

Through this project, I gained practical experience in:

1.  Understanding different capabilities of Large Language Models.
2.  Integrating Google Gemini API with Python.
3.  Designing prompts for different NLP tasks.
4.  Evaluating LLM responses using correctness ratings.
5.  Measuring API execution time and token usage.
6.  Handling temporary API failures through retry logic.
7.  Exporting evaluation results into CSV and Markdown reports.
8.  Comparing LLM performance across different tasks.

## Conclusion

This Capabilities Lab demonstrated how a Large Language Model can
perform multiple NLP and programming tasks using a single API
integration.

Google Gemini successfully completed all five evaluated capabilities,
achieving an average correctness score of **4.8/5**.

Classification was the best-performing task, while summarisation
received the lowest rating.

The project provided practical experience in LLM integration, prompt
engineering, qualitative evaluation, token tracking, and API error
handling.

## Author

**Kalyana Sundar**

GitHub: https://github.com/kalyanasundar66

**Project:** Week 4 -- Day 1 -- Task 1: Capabilities Lab
