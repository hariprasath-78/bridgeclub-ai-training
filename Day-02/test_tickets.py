test_tickets = [
    {
        "ticket": "My laptop is not turning on even after charging.",
        "label": "Technical Support"
    },
    {
        "ticket": "I forgot my account password. Please help me reset it.",
        "label": "Account Issue"
    },
    {
        "ticket": "I was charged twice for the same purchase.",
        "label": "Billing Issue"
    },
    {
        "ticket": "The application crashes whenever I click the login button.",
        "label": "Bug Report"
    },
    {
        "ticket": "I would like to know how to upgrade my current subscription.",
        "label": "General Inquiry"
    }
]

for item in test_tickets:
    print("Ticket:", item["ticket"])
    print("Expected Label:", item["label"])
    print("-------------------------")