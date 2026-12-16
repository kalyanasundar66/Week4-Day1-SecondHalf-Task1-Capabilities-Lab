# CAPABILITIES LAB - EVALUATION REPORT

**Provider:** Google Gemini

**Token note:** Calculated Total Tokens equals Input Tokens plus Output Tokens. Gemini Reported Total Tokens is taken directly from Gemini usage metadata. These totals may differ if Gemini accounts for additional token categories.

**Model:** gemini-3.8-flash

**Date:** 16-12-2026

## Evaluation Summary

| Task | Rating | Input Tokens | Output Tokens | Calculated Total | Gemini Reported Total | Time (Seconds) |
|---|---:|---:|---:|---:|---:|---:|
| Summarisation | 4/5 | 150 | 99 | 249 | 758 | 74.92 |
| Classification | 5/5 | 155 | 100 | 255 | 652 | 124.35 |
| Information Extraction | 5/5 | 168 | 123 | 291 | 889 | 333.36 |
| Translation | 5/5 | 158 | 136 | 294 | 1282 | 103.56 |
| Code Generation | 5/5 | 200 | 492 | 692 | 1314 | 110.58 |

## Detailed Task Results

### Summarisation

#### Prompt


Summarise the following customer support message
in three simple bullet points.

Focus on:
1. Customer problem
2. Important order details
3. Customer request

Use simple and clear English.

Customer message:

Hello, my name is Arun Kumar. I placed an order for a
laptop on 10 December 2026. My order number is ORD1025.

The delivery was expected on 14 December, but I have
not received it yet. I contacted customer support twice,
but I have not received a proper response.

I need the laptop urgently for my office work.
Please check the delivery status and help resolve
this issue as soon as possible.



#### Model Answer

Here is the summary of the message:

* **Customer Problem:** The ordered laptop was expected on 14 December but has not arrived, and previous support requests have not resolved the delay.
* **Order Details:** Order number ORD1025 (laptop) ordered by Arun Kumar on 10 December 2026.
* **Customer Request:** Check the delivery status and resolve the issue as soon as possible, as the laptop is urgently needed for office work.

**Correctness Rating:** 4/5

**Input Tokens:** 150

**Output Tokens:** 99

**Total Tokens:** 249

**Execution Time:** 74.92 seconds

**Suggested Improvement:** No

---

### Classification

#### Prompt


Classify the following customer support message.

Identify:

1. Category of the issue
2. Priority (Low, Medium or High)
3. Reason for selecting the priority

Return the result in a clear format.

Customer message:

Hello, my name is Arun Kumar. I placed an order for a
laptop on 10 December 2026. My order number is ORD1025.

The delivery was expected on 14 December, but I have
not received it yet. I contacted customer support twice,
but I have not received a proper response.

I need the laptop urgently for my office work.
Please check the delivery status and help resolve
this issue as soon as possible.



#### Model Answer

Here is the classification of the customer support message:

* **Category:** Order & Delivery / Delayed Shipment
* **Priority:** High
* **Reason:** 
  * **Repeat Contact:** The customer has already contacted support twice without receiving a proper resolution, increasing the risk of frustration and churn.
  * **Business Impact:** The item is a high-value product (laptop) needed urgently for office work.
  * **SLA Breach:** The delivery date has already passed.

**Correctness Rating:** 5/5

**Input Tokens:** 155

**Output Tokens:** 100

**Total Tokens:** 255

**Execution Time:** 124.35 seconds

**Suggested Improvement:** No

---

### Information Extraction

#### Prompt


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

Hello, my name is Arun Kumar. I placed an order for a
laptop on 10 December 2026. My order number is ORD1025.

The delivery was expected on 14 December, but I have
not received it yet. I contacted customer support twice,
but I have not received a proper response.

I need the laptop urgently for my office work.
Please check the delivery status and help resolve
this issue as soon as possible.



#### Model Answer

```json
{
  "customer_name": "Arun Kumar",
  "order_number": "ORD1025",
  "order_date": "10 December 2026",
  "expected_delivery_date": "14 December",
  "main_issue": "The order has not been received yet despite passing the expected delivery date, and customer support has not provided a proper response after being contacted twice.",
  "customer_request": "Check the delivery status and help resolve the issue as soon as possible."
}
```

**Correctness Rating:** 5/5

**Input Tokens:** 168

**Output Tokens:** 123

**Total Tokens:** 291

**Execution Time:** 333.36 seconds

**Suggested Improvement:** No

---

### Translation

#### Prompt


Translate the following customer support message
from English into natural Tamil.

Requirements:
1. Preserve the original meaning.
2. Keep the customer name unchanged.
3. Keep the order number unchanged.
4. Preserve the dates.

Customer message:

Hello, my name is Arun Kumar. I placed an order for a
laptop on 10 December 2026. My order number is ORD1025.

The delivery was expected on 14 December, but I have
not received it yet. I contacted customer support twice,
but I have not received a proper response.

I need the laptop urgently for my office work.
Please check the delivery status and help resolve
this issue as soon as possible.



#### Model Answer

வணக்கம், என் பெயர் Arun Kumar. நான் 10 December 2026 அன்று ஒரு லேப்டாப் ஆர்டர் செய்திருந்தேன். எனது ஆர்டர் எண் ORD1025.

அது 14 December அன்று டெலிவரி செய்யப்படும் என்று எதிர்பார்க்கப்பட்டது, ஆனால் எனக்கு இன்னும் வந்து சேரவில்லை. நான் வாடிக்கையாளர் சேவைப் பிரிவை இரண்டு முறை தொடர்பு கொண்டும், முறையான பதில் எதுவும் கிடைக்கவில்லை.

எனது அலுவலக வேலைக்கு இந்த லேப்டாப் அவசரமாகத் தேவைப்படுகிறது. எனவே, தயவுசெய்து இதன் டெலிவரி நிலையைச் சரிபார்த்து, இந்தப் பிரச்சனையை முடிந்தவரை விரைவில் தீர்க்க உதவுமாறு கேட்டுக்கொள்கிறேன்.

**Correctness Rating:** 5/5

**Input Tokens:** 158

**Output Tokens:** 136

**Total Tokens:** 294

**Execution Time:** 103.56 seconds

**Suggested Improvement:** Yes

---

### Code Generation

#### Prompt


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

Hello, my name is Arun Kumar. I placed an order for a
laptop on 10 December 2026. My order number is ORD1025.

The delivery was expected on 14 December, but I have
not received it yet. I contacted customer support twice,
but I have not received a proper response.

I need the laptop urgently for my office work.
Please check the delivery status and help resolve
this issue as soon as possible.



#### Model Answer

Here is the beginner-friendly Python solution with clear comments explaining each step.

```python
def classify_ticket(message):
    # Convert the message to lowercase so matching works regardless of capitalization
    text = message.lower()

    # Check for High priority keywords
    if "urgent" in text or "immediately" in text or "critical" in text:
        return "High"

    # Check for Medium priority keywords
    elif "delay" in text or "problem" in text:
        return "Medium"

    # Default to Low priority if no keywords are matched
    else:
        return "Low"


# ----------------------------
# Example 1: The context message (contains the word "urgently")
# ----------------------------
message_1 = """
Hello, my name is Arun Kumar. I placed an order for a
laptop on 10 December 2026. My order number is ORD1025.

The delivery was expected on 14 December, but I have
not received it yet. I contacted customer support twice,
but I have not received a proper response.

I need the laptop urgently for my office work.
Please check the delivery status and help resolve
this issue as soon as possible.
"""

priority_1 = classify_ticket(message_1)
print(f"Ticket 1 Priority: {priority_1}")
# Output: Ticket 1 Priority: High


# ----------------------------
# Example 2: A message reporting a delay
# ----------------------------
message_2 = "Hi, there is a delay in shipping my package. Can you please check?"

priority_2 = classify_ticket(message_2)
print(f"Ticket 2 Priority: {priority_2}")
# Output: Ticket 2 Priority: Medium
```

### How it works:
1. `.lower()` turns all letters into lowercase so words like `"URGENT"` or `"Urgent"` are still caught.
2. The `in` operator checks if the keyword appears anywhere in the text (for example, `"urgent"` is found inside `"urgently"`).
3. The `if` / `elif` / `else` structure ensures tickets are evaluated in order of importance (High first, then Medium, then Low).

**Correctness Rating:** 5/5

**Input Tokens:** 200

**Output Tokens:** 492

**Total Tokens:** 692

**Execution Time:** 110.58 seconds

**Suggested Improvement:** No

---

## Best and Worst Performing Tasks

### Best Task: Classification (5/5)

The model performed best in classification because it correctly identified the customer's issue as a delayed delivery.
It assigned High priority based on repeated support contacts and the urgent need for the laptop.
The explanation clearly described the business impact and the missed delivery date.
The classification was accurate, relevant, and useful for customer support ticket management.

### Worst Task: Summarisation (4/5)

Summarisation received the lowest rating because some details could be presented more clearly.
The summary correctly identified the customer's issue and important order information.
However, the customer's repeated attempts to contact support could be highlighted more strongly.
A more concise summary with all critical details would improve its usefulness.

Note: Tasks are selected using the correctness ratings entered during evaluation. If ratings are tied, the first matching task is displayed.
