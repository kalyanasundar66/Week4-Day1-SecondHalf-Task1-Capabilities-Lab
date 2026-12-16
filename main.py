
import os
import csv
import time
from datetime import datetime

from dotenv import load_dotenv
from google import genai


# ============================================================
# WEEK 4 - DAY 1 - TASK 1
# CAPABILITIES LAB
# Using Google Gemini API
# ============================================================


# ------------------------------------------------------------
# 1. LOAD API CONFIGURATION
# ------------------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Please check your .env file."
    )

client = genai.Client(api_key=API_KEY)


# ------------------------------------------------------------
# 2. SAMPLE CUSTOMER SUPPORT TEXT
# ------------------------------------------------------------

sample_text = """
Hello, my name is Arun Kumar. I placed an order for a
laptop on 10 December 2026. My order number is ORD1025.

The delivery was expected on 14 December, but I have
not received it yet. I contacted customer support twice,
but I have not received a proper response.

I need the laptop urgently for my office work.
Please check the delivery status and help resolve
this issue as soon as possible.
"""


# ------------------------------------------------------------
# 3. DEFINE FIVE LLM TASKS
# ------------------------------------------------------------

tasks = [

    {
        "name": "Summarisation",

        "prompt": f"""
Summarise the following customer support message
in three simple bullet points.

Focus on:
1. Customer problem
2. Important order details
3. Customer request

Use simple and clear English.

Customer message:
{sample_text}
"""
    },

    {
        "name": "Classification",

        "prompt": f"""
Classify the following customer support message.

Identify:

1. Category of the issue
2. Priority (Low, Medium or High)
3. Reason for selecting the priority

Return the result in a clear format.

Customer message:
{sample_text}
"""
    },

    {
        "name": "Information Extraction",

        "prompt": f"""
Extract the following information from the
customer support message.

- Customer name
- Order number
- Order date
- Expected delivery date
- Main issue
- Customer request

Return the extracted information as valid JSON.

Do not add information that is not present
in the message.

Customer message:
{sample_text}
"""
    },

    {
        "name": "Translation",

        "prompt": f"""
Translate the following customer support message
from English into natural Tamil.

Requirements:
1. Preserve the original meaning.
2. Keep the customer name unchanged.
3. Keep the order number unchanged.
4. Preserve the dates.

Customer message:
{sample_text}
"""
    },

    {
        "name": "Code Generation",

        "prompt": f"""
Write a beginner-friendly Python function
to classify customer support tickets by priority.

Requirements:

1. Accept a customer message as input.
2. Return High if it contains words such as
   urgent, immediately or critical.
3. Return Medium if it contains words such as
   delay or problem.
4. Otherwise return Low.
5. Include two example function calls.

Use simple Python code with comments.

Customer message for context:
{sample_text}
"""
    }

]


# ------------------------------------------------------------
# 4. RUN ONE GEMINI API CALL
# ------------------------------------------------------------

def run_task(task):

    print("\n" + "=" * 70)
    print("TASK:", task["name"])
    print("=" * 70)

    print("\nSending prompt to Gemini...")

    start_time = time.perf_counter()

    try:

        # Retry temporary Gemini service/rate-limit errors.
        # Wait 5, 10, and 20 seconds between attempts.
        max_retries = 3
        response = None

        for attempt in range(max_retries + 1):
            try:
                response = client.models.generate_content(
                    model=MODEL,
                    contents=task["prompt"]
                )
                break

            except Exception as error:
                error_message = str(error)
                temporary_error = any(
                    code in error_message
                    for code in ("429", "500", "502", "503", "504")
                )

                if temporary_error and attempt < max_retries:
                    wait_seconds = 5 * (2 ** attempt)
                    print(
                        f"Temporary Gemini service error. "
                        f"Retrying in {wait_seconds} seconds "
                        f"(attempt {attempt + 1}/{max_retries})..."
                    )
                    time.sleep(wait_seconds)
                    continue

                raise

        end_time = time.perf_counter()

        # Get model answer
        answer = response.text or ""

        # Calculate execution time
        elapsed_time = end_time - start_time

        # Read Gemini usage metadata. Keep both totals separately:
        # Input + Output calculated locally, and the total reported by Gemini.
        usage = response.usage_metadata

        if usage is not None:
            input_tokens = usage.prompt_token_count or 0
            output_tokens = usage.candidates_token_count or 0
            calculated_total_tokens = input_tokens + output_tokens
            gemini_reported_total_tokens = (
                usage.total_token_count
                if usage.total_token_count is not None
                else 0
            )
        else:
            input_tokens = 0
            output_tokens = 0
            calculated_total_tokens = 0
            gemini_reported_total_tokens = 0

        print("\nMODEL ANSWER")
        print("-" * 70)
        print(answer)

        print("\nTOKEN USAGE")
        print("-" * 70)

        print("Input Tokens            :", input_tokens)
        print("Output Tokens           :", output_tokens)
        print("Calculated Total Tokens :", calculated_total_tokens)
        print("Gemini Reported Total   :", gemini_reported_total_tokens)

        print(
            "Execution Time:",
            round(elapsed_time, 2),
            "seconds"
        )

        # Ask for correctness rating
        while True:

            try:

                rating = int(
                    input("\nRate correctness (1 to 5): ")
                )

                if 1 <= rating <= 5:
                    break

                print("Please enter a number between 1 and 5.")

            except ValueError:

                print("Invalid input. Enter a number from 1 to 5.")

        # Ask for improvement suggestion
        improvement = input(
            "\nWhat specific improvement would you suggest? "
            "Enter one clear suggestion (or 'No improvement needed'): "
        ).strip()

        if not improvement:
            improvement = "No improvement suggestion provided."

        # Store results
        result = {

            "task": task["name"],

            "prompt": task["prompt"],

            "answer": answer,

            "rating": rating,

            "input_tokens": input_tokens,

            "output_tokens": output_tokens,

            "calculated_total_tokens": calculated_total_tokens,
            "gemini_reported_total_tokens": gemini_reported_total_tokens,

            "time": round(elapsed_time, 2),

            "improvement": improvement

        }

        return result

    except Exception as error:

        print("\nGEMINI API ERROR:", error)

        return None


# ------------------------------------------------------------
# 5. SAVE RESULTS INTO CSV
# ------------------------------------------------------------

def save_csv(results):

    filename = "capabilities_results.csv"

    columns = [

        "Task",
        "Prompt",
        "Answer",
        "Rating",
        "Input Tokens",
        "Output Tokens",
        "Calculated Total Tokens",
        "Gemini Reported Total Tokens",
        "Time (Seconds)",
        "Improvement"

    ]

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=columns
        )

        writer.writeheader()

        for result in results:

            writer.writerow({

                "Task": result["task"],

                "Prompt": result["prompt"],

                "Answer": result["answer"],

                "Rating": result["rating"],

                "Input Tokens": result["input_tokens"],

                "Output Tokens": result["output_tokens"],

                "Calculated Total Tokens": result["calculated_total_tokens"],
                "Gemini Reported Total Tokens": result["gemini_reported_total_tokens"],

                "Time (Seconds)": result["time"],

                "Improvement": result["improvement"]

            })

    print("\nCSV report saved successfully:", filename)


# ------------------------------------------------------------
# 6. GET FOUR-LINE EVALUATION
# ------------------------------------------------------------

def get_four_line_explanation(title):

    print("\n" + "=" * 70)

    print(title)

    print("Please enter exactly four lines.")

    print("=" * 70)

    lines = []

    for number in range(1, 5):

        line = input(f"Line {number}: ").strip()

        while not line:

            print("This line cannot be empty.")

            line = input(f"Line {number}: ").strip()

        lines.append(line)

    return "\n".join(lines)


# ------------------------------------------------------------
# 7. SAVE RESULTS INTO MARKDOWN
# ------------------------------------------------------------

def save_markdown(results, best_reason, worst_reason):

    filename = "capabilities_report.md"

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("# CAPABILITIES LAB - EVALUATION REPORT\n\n")

        file.write("**Provider:** Google Gemini\n\n")

        file.write(
            "**Token note:** Calculated Total Tokens equals Input Tokens "
            "plus Output Tokens. Gemini Reported Total Tokens is taken "
            "directly from Gemini usage metadata. These totals may differ "
            "if Gemini accounts for additional token categories.\n\n"
        )

        file.write(f"**Model:** {MODEL}\n\n")

        file.write(
            f"**Date:** {datetime.now().strftime('%d-%m-%Y')}\n\n"
        )

        # Evaluation summary table
        file.write("## Evaluation Summary\n\n")

        file.write(
            "| Task | Rating | Input Tokens | Output Tokens | Calculated Total | Gemini Reported Total | Time (Seconds) |\n"
        )

        file.write(
            "|---|---:|---:|---:|---:|---:|---:|\n"
        )

        for result in results:

            file.write(

                f"| {result['task']} "
                f"| {result['rating']}/5 "
                f"| {result['input_tokens']} "
                f"| {result['output_tokens']} "
                f"| {result['calculated_total_tokens']} "
                f"| {result['gemini_reported_total_tokens']} "
                f"| {result['time']} |\n"

            )

        # Detailed task results
        file.write("\n## Detailed Task Results\n")

        for result in results:

            file.write(f"\n### {result['task']}\n\n")

            file.write("#### Prompt\n\n")

            file.write(result["prompt"] + "\n\n")

            file.write("#### Model Answer\n\n")

            file.write(result["answer"] + "\n\n")

            file.write(
                f"**Correctness Rating:** {result['rating']}/5\n\n"
            )

            file.write(
                f"**Input Tokens:** {result['input_tokens']}\n\n"
            )

            file.write(
                f"**Output Tokens:** {result['output_tokens']}\n\n"
            )

            file.write(
                f"**Total Tokens:** {result['calculated_total_tokens']}\n\n"
            )

            file.write(
                f"**Execution Time:** {result['time']} seconds\n\n"
            )

            file.write(
                f"**Suggested Improvement:** "
                f"{result['improvement']}\n\n"
            )

            file.write("---\n")

        # Find highest and lowest rated tasks
        best_task = max(
            results,
            key=lambda x: x["rating"]
        )

        worst_task = min(
            results,
            key=lambda x: x["rating"]
        )

        # Best and worst explanation
        file.write("\n## Best and Worst Performing Tasks\n\n")

        file.write(
            f"### Best Task: {best_task['task']} "
            f"({best_task['rating']}/5)\n\n"
        )

        file.write(best_reason + "\n\n")

        file.write(
            f"### Worst Task: {worst_task['task']} "
            f"({worst_task['rating']}/5)\n\n"
        )

        file.write(worst_reason + "\n\n")

        file.write(
            "Note: Tasks are selected using the correctness "
            "ratings entered during evaluation. "
            "If ratings are tied, the first matching task is displayed.\n"
        )

    print("Markdown report saved successfully:", filename)


# ------------------------------------------------------------
# 8. MAIN PROGRAM
# ------------------------------------------------------------

def main():

    print("=" * 70)

    print("                 CAPABILITIES LAB")

    print("              WEEK 4 - DAY 1 - TASK 1")

    print("=" * 70)

    print("\nProvider: Google Gemini")

    print("Model:", MODEL)

    print("Total Tasks:", len(tasks))

    print("\nStarting capability evaluation...")

    results = []

    # Run all five tasks
    for task in tasks:

        result = run_task(task)

        if result is None:

            print("\nEvaluation stopped because the API call failed "
                  "after the retry attempts.")

            if results:
                save_csv(results)
                print(
                    f"A partial CSV checkpoint containing {len(results)} "
                    "completed tasks has been saved."
                )

            print(
                "Wait a few minutes and run the program again. "
                "The Markdown report is created only after all five tasks "
                "are completed."
            )

            return

        results.append(result)

        # Save completed task results immediately as a checkpoint.
        # This preserves earlier completed tasks if a later API call fails.
        save_csv(results)
        print(
            f"Checkpoint saved: {len(results)} of {len(tasks)} "
            "tasks completed."
        )

    # Identify best and worst tasks
    best_task = max(
        results,
        key=lambda x: x["rating"]
    )

    worst_task = min(
        results,
        key=lambda x: x["rating"]
    )

    # Get personal evaluation
    print("\nBest rated task:", best_task["task"])

    best_reason = get_four_line_explanation(
        "WHY DID THE MODEL PERFORM BEST?"
    )

    print("\nLowest rated task:", worst_task["task"])

    worst_reason = get_four_line_explanation(
        "WHY DID THE MODEL PERFORM WORST?"
    )

    # Generate CSV and Markdown reports
    save_csv(results)

    save_markdown(
        results,
        best_reason,
        worst_reason
    )

    # Final summary
    print("\n" + "=" * 70)

    print("              FINAL EVALUATION SUMMARY")

    print("=" * 70)

    for result in results:

        print(
            f"{result['task']:<25} "
            f"Rating: {result['rating']}/5 "
            f"Input+Output: {result['calculated_total_tokens']} "
            f"Gemini Total: {result['gemini_reported_total_tokens']} "
            f"Time: {result['time']} sec"
        )

    print("\nBest Task :", best_task["task"])

    print("Worst Task:", worst_task["task"])

    print("\nGENERATED FILES")

    print("1. capabilities_results.csv")

    print("2. capabilities_report.md")

    print("\nALL FIVE TASKS COMPLETED SUCCESSFULLY!")

    print("=" * 70)


# ------------------------------------------------------------
# 9. PROGRAM ENTRY POINT
# ------------------------------------------------------------

if __name__ == "__main__":

    try:

        main()

    finally:

        client.close()
