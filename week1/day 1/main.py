
def process_enquiry(customer_name, business, requirement, budget):

    if budget >= 50000:
        priority = "High"
    elif budget >= 20000:
        priority = "Medium"
    else:
        priority = "Low"

    enquiry = {
        "customer_name": customer_name,
        "business": business,
        "requirement": requirement,
        "budget": budget,
        "priority": priority
    }

    return enquiry


customer = input("Customer name: ")
business = input("Business type: ")
requirement = input("Requirement: ")
budget = float(input("Budget: "))

result = process_enquiry(
    customer,
    business,
    requirement,
    budget
)

print("\n--- Customer Enquiry Result ---")

for key, value in result.items():
    print(f"{key}: {value}")
