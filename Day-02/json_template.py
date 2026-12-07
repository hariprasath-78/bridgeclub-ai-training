
import json
import llm

# Select Groq model
model = llm.get_model("groq/openai/gpt-oss-120b")

# Input ticket
ticket = """
I need a refund for my last purchase.
"""

# JSON template prompt
system_prompt = """
You are a customer support ticket classifier.

Classify the input ticket and generate five fictional
customer support tickets.

Use only these categories:
Billing, Technical, Account.

Return ONLY valid JSON in the following format:

{
    "tickets": [
        {
            "id": 1,
            "text": "Ticket description",
            "label": "Category"
        }
    ],
    "total_count": 5
}

Requirements:
1. Return exactly five tickets.
2. Include the original input ticket.
3. Generate four additional fictional tickets.
4. Assign the correct category to each ticket.
5. Set total_count to the number of tickets.
6. Do not include Markdown or explanations.
"""

# Send request to LLM
response = model.prompt(
    ticket,
    system=system_prompt,
    temperature=0
).text().strip()

print("LLM Response:")
print(response)

# Validate JSON response
try:
    data = json.loads(response)

    tickets = data["tickets"]
    total_count = data["total_count"]

    print("\nJSON Validation: SUCCESS")
    print("Total Tickets:", len(tickets))
    print("Reported Count:", total_count)

    if len(tickets) == 5 and total_count == 5:
        print("Ticket Count Validation: PASSED")
    else:
        print("Ticket Count Validation: FAILED")

    print("\nAll Five Tickets:")

    for t in tickets:
        print(f"\nID: {t['id']}")
        print(f"Ticket: {t['text']}")
        print(f"Label: {t['label']}")

except (json.JSONDecodeError, KeyError, TypeError) as e:
    print("\nJSON Validation: FAILED")
    print("Error:", e)
