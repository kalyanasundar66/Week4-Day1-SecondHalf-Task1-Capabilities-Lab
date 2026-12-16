# Capabilities Lab – Week 4 Day 1 – Task 1

## Project Overview

This project evaluates five major capabilities of a Large Language Model (LLM) using the Google Gemini API.

The objective is to understand how an LLM performs different language-related tasks and evaluate its responses based on correctness, quality, token usage, and execution time.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK (`google-genai`)
- python-dotenv
- CSV
- Markdown

## LLM Configuration

- **Provider:** Google Gemini
- **Model:** gemini-3.8-flash

## Tasks Performed

The same customer support sample message was used to evaluate five LLM capabilities.

1. **Summarisation:** Summarised the customer's complaint, important order details, and request.
2. **Classification:** Identified the support ticket category and priority.
3. **Information Extraction:** Extracted customer details, order information, main issue, and customer request in JSON format.
4. **Translation:** Translated the English customer message into Tamil.
5. **Code Generation:** Generated a beginner-friendly Python function to classify customer support tickets by priority.

## Evaluation Results

| Task | Rating | Input Tokens | Output Tokens | Reported Total Tokens | Time (Seconds) |
|---|---:|---:|---:|---:|---:|
| Summarisation | 5/5 | 150 | 106 | 668 | 110.33 |
| Classification | 5/5 | 155 | 116 | 652 | 85.99 |
| Information Extraction | 5/5 | 168 | 123 | 958 | 11.17 |
| Translation | 3/5 | 158 | 142 | 1262 | 18.62 |
| Code Generation | 5/5 | 200 | 398 | 1237 | 18.07 |

*Note: The reported total token values should be verified against the input and output token counts before final submission.*

## Best Performing Task

**Summarisation – 5/5**

The model performed best in summarisation because it identified all the important details correctly.

It clearly explained the customer's problem, order number, and expected delivery date.

The summary was concise, well-organised, and easy to understand.

It retained the customer's urgency and request for a quick resolution without changing the meaning.

## Worst Performing Task

**Translation – 3/5**

The Tamil translation communicated the main message but was not fully natural in its wording.

Some English terms, such as dates and technical expressions, were retained instead of being translated.

The translation could be improved by using more fluent and consistent Tamil expressions.

A more natural translation would make the message easier for Tamil-speaking customers to understand.

## Project Structure

```text
Capabilities Lab/
│
├── main.py
├── test_api.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── capabilities_results.csv
└── capabilities_report.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd "Capabilities Lab"
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
```

Replace the placeholder with your own API key. Never upload the `.env` file or expose your API key publicly.

### 6. Run the project

```bash
python main.py
```

The program sends five prompts to Gemini, displays the model answers, collects correctness ratings and improvement suggestions, and records execution times and token usage.

## Generated Outputs

### capabilities_results.csv

Contains the evaluation table with:

- Task
- Prompt
- Answer
- Rating
- Input Tokens
- Output Tokens
- Total Tokens
- Time (Seconds)
- Improvement

### capabilities_report.md

Contains the detailed evaluation report, including all five prompts and answers, ratings, token usage, execution times, and best/worst task explanations.

## Key Learnings

- Understood the different capabilities of Large Language Models.
- Practised prompt design for five different NLP tasks.
- Learned to evaluate LLM responses using correctness ratings.
- Compared model performance across multiple tasks.
- Recorded token usage and execution time.
- Understood the importance of qualitative evaluation and identifying areas for improvement.

## Conclusion

The Capabilities Lab successfully demonstrated five important LLM capabilities using the Google Gemini API.

Summarisation achieved the highest evaluation rating, while Translation received the lowest rating and offered opportunities for improvement.

This exercise provided practical experience in prompt engineering, LLM evaluation, token monitoring, and performance analysis.