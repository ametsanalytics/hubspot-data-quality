import json
import random
from datetime import datetime, timedelta

# ---- CONFIG ----
NUM_CONTACTS = 1000
NUM_COMPANIES = 100
NUM_DEALS = 300
NUM_ENGAGEMENTS = 2000

domains = ["example.com", "business.co.uk", "startup.io"]
industries = ["Tech", "Finance", "Healthcare", "Retail"]
deal_stages = ["lead", "qualified", "proposal", "contractsent", "closedwon", "closedlost"]

# ---- HELPERS ----
def random_date():
    start = datetime(2025, 1, 1)
    return (start + timedelta(days=random.randint(0, 450))).isoformat()

def random_name():
    first = random.choice(["John", "Sarah", "Alex", "Emma", "Chris", "Olivia"])
    last = random.choice(["Smith", "Jones", "Brown", "Taylor", "Wilson"])
    return first, last

# ---- COMPANIES ----
companies = []
for i in range(NUM_COMPANIES):
    companies.append({
        "id": f"comp_{i}",
        "properties": {
            "name": f"Company_{i}",
            "industry": random.choice(industries),
            "country": "UK",
            "numberofemployees": random.randint(10, 500),
            "createdate": random_date()
        }
    })

# ---- CONTACTS ----
contacts = []
for i in range(NUM_CONTACTS):
    first, last = random_name()
    contacts.append({
        "vid": i,
        "properties": {
            "email": f"{first.lower()}.{last.lower()}{i}@{random.choice(domains)}",
            "firstname": first,
            "lastname": last,
            "lifecyclestage": random.choice(["lead", "opportunity", "customer"]),
            "createdate": random_date()
        }
    })

# ---- DEALS ----
deals = []
for i in range(NUM_DEALS):
    contact_id = random.randint(0, NUM_CONTACTS - 1)
    company_id = f"comp_{random.randint(0, NUM_COMPANIES - 1)}"
    stage = random.choice(deal_stages)

    deals.append({
        "dealId": f"deal_{i}",
        "properties": {
            "dealname": f"Deal_{i}",
            "amount": random.randint(1000, 50000),
            "dealstage": stage,
            "closedate": random_date()
        },
        "associations": {
            "contacts": [contact_id],
            "companies": [company_id]
        }
    })

# ---- ENGAGEMENTS ----
engagements = []
for i in range(NUM_ENGAGEMENTS):
    engagements.append({
        "engagement": {
            "id": f"eng_{i}",
            "type": random.choice(["EMAIL", "CALL", "MEETING"]),
            "timestamp": random_date()
        },
        "associations": {
            "contactIds": [random.randint(0, NUM_CONTACTS - 1)]
        }
    })

# ---- SAVE ----
with open("sample_data/generated/contacts.json", "w") as f:
    json.dump(contacts, f)

with open("sample_data/generated/companies.json", "w") as f:
    json.dump(companies, f)

with open("sample_data/generated/deals.json", "w") as f:
    json.dump(deals, f)

with open("sample_data/generated/engagements.json", "w") as f:
    json.dump(engagements, f)

print("HubSpot-style dataset generated ✅")