
import json
import llm

# Select Groq model
model = llm.get_model("groq/openai/gpt-oss-120b")

# Load five test tickets
with open("tickets.json", "r") as f:
    tickets = json.load(f)

# Zero-shot prompt (without examples)
zero_shot_system = (
    "Classify the support ticket into exactly one category: "
    "Billing, Technical, or Account. "
    "Reply with only the category name."
)

# Few-shot prompt (with examples)
few_shot_system = (
    "Classify the support ticket into exactly one category: "
    "Billing, Technical, or Account. "
    "Reply with only the category name.\n\n"

    "Examples:\n"
    "Ticket: 'I need a refund for last month.' -> Billing\n"
    "Ticket: 'The dashboard won't load on Safari.' -> Technical\n"
    "Ticket: 'I forgot my password and need a reset.' -> Account"
)

# Function to evaluate prompts
def evaluate(name, system_prompt):

    score = 0

    print(f"\n========== {name} ==========")

    for t in tickets:

        # Send ticket to the model
        response = model.prompt(
            t["text"],
            system=system_prompt,
            temperature=0
        ).text().strip()

        # Compare expected and predicted labels
        match = response.lower() == t["label"].lower()

        if match:
            score += 1

        print(f"\nTicket ID: {t['id']}")
        print(f"Ticket: {t['text']}")
        print(f"Expected: {t['label']}")
        print(f"Predicted: {response}")
        print(f"Correct: {match}")

    # Calculate accuracy
    accuracy = (score / len(tickets)) * 100

    print(f"\n{name} Score: {score}/{len(tickets)}")
    print(f"{name} Accuracy: {accuracy:.2f}%")


# Run both experiments
evaluate("Zero-Shot", zero_shot_system)

evaluate("Few-Shot", few_shot_system)

print("\n========== COMPARISON COMPLETED ==========")
