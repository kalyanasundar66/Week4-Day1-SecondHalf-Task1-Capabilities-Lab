# CAPABILITIES LAB - EVALUATION REPORT

**Provider:** Google Gemini

**Model:** gemini-3.8-flash

**Date:** 16-12-2026

## Evaluation Summary

| Task | Rating | Input Tokens | Output Tokens | Total Tokens | Time (Seconds) |
|---|---:|---:|---:|---:|---:|
| Summarisation | 5/5 | 150 | 106 | 668 | 110.33 |
| Classification | 5/5 | 155 | 116 | 652 | 85.99 |
| Information Extraction | 5/5 | 168 | 123 | 958 | 11.17 |
| Translation | 3/5 | 158 | 142 | 1262 | 18.62 |
| Code Generation | 5/5 | 200 | 398 | 1237 | 18.07 |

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

* **Customer problem:** The laptop has not been delivered yet (it was due on 14 December), and earlier attempts to get help from customer support were unsuccessful.
* **Important order details:** Order number is ORD1025, placed by Arun Kumar for a laptop on 10 December 2026.
* **Customer request:** Please check the current delivery status and resolve the delay as soon as possible because the laptop is urgently needed for work.

**Correctness Rating:** 5/5

**Input Tokens:** 150

**Output Tokens:** 106

**Total Tokens:** 668

**Execution Time:** 110.33 seconds

**Suggested Improvement:** yes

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

* **Category:** Shipping & Delivery (Delayed Delivery / Order Tracking)
* **Priority:** High
* **Reason for Priority:** 
  * **Repeated Contact:** The customer has already reached out twice without receiving a proper resolution, increasing the risk of escalation and customer dissatisfaction.
  * **High Impact:** The delayed item (a laptop) is urgently required for office work, directly impacting the customer's daily job.
  * **Overdue Delivery:** The shipment has passed its committed delivery date.

**Correctness Rating:** 5/5

**Input Tokens:** 155

**Output Tokens:** 116

**Total Tokens:** 652

**Execution Time:** 85.99 seconds

**Suggested Improvement:** no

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
  "main_issue": "The order has not been received yet despite the expected delivery date passing, and customer support has not provided a proper response after being contacted twice.",
  "customer_request": "Check the delivery status and help resolve the issue as soon as possible."
}
```

**Correctness Rating:** 5/5

**Input Tokens:** 168

**Output Tokens:** 123

**Total Tokens:** 958

**Execution Time:** 11.17 seconds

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

இது 14 December அன்று டெலிவரி செய்யப்படும் என எதிர்பார்க்கப்பட்டது, ஆனால் எனக்கு இதுவரை வந்து சேரவில்லை. நான் வாடிக்கையாளர் ஆதரவுப் பிரிவை இரண்டு முறை தொடர்புகொண்டும் எனக்குச் சரியான பதில் கிடைக்கவில்லை.

எனது அலுவலகப் பணிகளுக்கு இந்த லேப்டாப் அவசரமாகத் தேவைப்படுகிறது. தயவுசெய்து இதன் டெலிவரி நிலையைச் சரிபார்த்து, இந்தப் பிரச்சினைக்கு எவ்வளவு விரைவில் முடியுமோ அவ்வளவு விரைவில் தீர்வு காண உதவுமாறு கேட்டுக்கொள்கிறேன்.

**Correctness Rating:** 3/5

**Input Tokens:** 158

**Output Tokens:** 142

**Total Tokens:** 1262

**Execution Time:** 18.62 seconds

**Suggested Improvement:** yes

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

Here is a simple, beginner-friendly Python function to classify support tickets by priority:

```python
def classify_ticket_priority(message):
    # Convert the message to lowercase so capitalization doesn't affect the search
    text = message.lower()

    # Check for High priority keywords
    if "urgent" in text or "immediately" in text or "critical" in text:
        return "High"

    # Check for Medium priority keywords
    elif "delay" in text or "problem" in text:
        return "Medium"

    # Default to Low priority if no keywords match
    else:
        return "Low"


# ==========================================
# Example 1: Using the provided context message
# ==========================================
customer_message_1 = """
Hello, my name is Arun Kumar. I placed an order for a
laptop on 10 December 2026. My order number is ORD1025.

The delivery was expected on 14 December, but I have
not received it yet. I contacted customer support twice,
but I have not received a proper response.

I need the laptop urgently for my office work.
Please check the delivery status and help resolve
this issue as soon as possible.
"""

priority_1 = classify_ticket_priority(customer_message_1)
print("Example 1 Priority:", priority_1)
# Output: High (matches "urgently" / "urgent")


# ==========================================
# Example 2: A routine follow-up message
# ==========================================
customer_message_2 = "Can you please send me an updated invoice for my order?"

priority_2 = classify_ticket_priority(customer_message_2)
print("Example 2 Priority:", priority_2)
# Output: Low
```

**Correctness Rating:** 5/5

**Input Tokens:** 200

**Output Tokens:** 398

**Total Tokens:** 1237

**Execution Time:** 18.07 seconds

**Suggested Improvement:** no

---

## Best and Worst Performing Tasks

### Best Task: Summarisation (5/5)

The model performed best in summarisation because it identified all the important details correctly.
It clearly explained the customer's problem, order number, and expected delivery date.
The summary was concise, well-organised, and easy to understand.
It retained the customer's urgency and request for a quick resolution without changing the meaning.

### Worst Task: Translation (3/5)

The Tamil translation communicated the main message but was not fully natural in its wording.
Some English terms, such as dates and technical expressions, were retained instead of being translated.
The translation could be improved by using more fluent and consistent Tamil expressions.
A more natural translation would make the message easier for Tamil-speaking customers to understand.

Note: Tasks are selected using the correctness ratings entered during evaluation. If ratings are tied, the first matching task is displayed.
