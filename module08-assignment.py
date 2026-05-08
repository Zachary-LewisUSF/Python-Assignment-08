# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
# Store in variable: services
# Example: services = {"Web Development": 150, "Data Analysis": 175, ...}
# Include at least 5 different services
services = {"Web development": 50, "Data organization": 50, "cybersecurity": 60, "Optimization": 50, "Debugging": 40}
# TODO 2: Create customer dictionaries
# Each customer should have: company_name, contact_person, email, phone
# Create at least 4 customer dictionaries
# Example: customer1 = {"company_name": "ABC Corp", "contact_person": "John Smith", ...}
customer1 = {"company_name": "elcorp", "contact_person": "John Shitz", "email": "Johnshitz15@gmail.com", "phone": "123-456-7896"}
customer2 = {"company_name": "yates corp", "contact_person": "Solomon Millhorn", "email": "solon123@gmail.com", "phone": "456-789-1234"}
customer3 = {"company_name": "laecorp", "contact_person": "Nick benelfiko", "email": "nbenelfiko@gmail.com", "phone": "777-589-987"}
customer4 = {"company_name": "nelcorp", "contact_person": "Sarah Heln", "email": "sarhan@gmail.com", "phone": "456-789-5555"}

# TODO 3: Create a master customers dictionary
# Store in variable: customers
# Use customer IDs as keys and customer dictionaries as values
# Example: customers = {"C001": customer1, "C002": customer2, ...}
customers = {"C001": customer1, "C002": customer2, "C003": customer3, "C004": customer4}
# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)
# Add your code here to display all customer information
print(customers)
# TODO 5: Look up specific customers
# Use dictionary access to:
# - Get and display customer C002's information (store in c002_info)
# - Get and display customer C003's contact person (store in c003_contact)
# - Try to get customer C999 (doesn't exist) using .get() with a default message (store in c999_info)

print("\n\nCustomer Lookups:")
print("-" * 60)
# Add your code here
c002_info = customers["C002"]
print(c002_info)
c003_contact = customers["C003"]["contact_person"]
print(c003_contact)

# TODO 6: Update customer information
# - Change customer C001's phone number
# - Add a new field "industry" to customer C002
# - Display the updated customer information

print("\n\nUpdating Customer Information:")
print("-" * 60)
# Add your code here
customers["C001"]["phone"] = "345789789"
print(customers["C001"]["phone"])
customers["C002"]["industry"] = "Manufacturing"
print(customers["C002"]["industry"])
# TODO 7: Create project dictionaries for each customer
# Each project: {"name": "Project Name", "service": "Service Type", "hours": X, "budget": Y}
# Create a projects dictionary where customer IDs map to lists of projects
# Store in variable: projects
# Example: projects = {"C001": [project1, project2], "C002": [project3], ...}

print("\n\nProject Information:")
print("-" * 60)
# Add your code here
c001_project1 = {"name": "Website Redesign", "service": "Web development", "hours": 40, "budget": 5000}
c001_project2 = {"name": "System Debugging", "service": "Debugging", "hours": 12, "budget": 800}
c002_project1 = {"name": "Data Cleanup", "service": "Data organization", "hours": 25, "budget": 2000}
c003_project1 = {"name": "Cybersecurity Audit", "service": "cybersecurity", "hours": 30, "budget": 4500}
c003_project2 = {"name": "Performance Optimization", "service": "Optimization", "hours": 18, "budget": 1500}
c004_project1 = {"name": "Network Debugging", "service": "Debugging", "hours": 10, "budget": 600}

projects = {
    "C001": [c001_project1, c001_project2],
    "C002": [c002_project1],
    "C003": [c003_project1, c003_project2],
    "C004": [c004_project1]
}


for cid, plist in projects.items():
    print(f"{cid}:")
    for p in plist:
        print( p)



# TODO 8: Calculate project costs
# For each project, calculate: cost = hourly_rate * hours
# Display each project with its calculated cost

print("\n\nProject Cost Calculations:")
print("-" * 60)
# Add your code here
for cid, plist in projects.items():
    print(f"{cid}:")
    for p in plist:
        service_type = p["service"]
        hours = p["hours"]
        hourly_rate = services.get(service_type, 0)
        cost = hourly_rate * hours

        print(f"  - {p['name']} | Service: {service_type} | Hours: {hours} | Rate: ${hourly_rate}/hr | Cost: ${cost}")


# TODO 9: Customer statistics using dictionary methods
# Display:
# - All customer IDs using .keys()
# - All customer companies using .values() and extracting company names
# - Count of total customers using len()

print("\n\nCustomer Statistics:")
print("-" * 60)
# Add your code here
print("\n\nCustomer Statistics:")
print("-" * 60)
print("Customer IDs:")
print(list(customers.keys()))
print("\nCustomer Companies:")
company_names = [cust["company_name"] for cust in customers.values()]
print(company_names)
print("\nTotal Customers:")
print(len(customers))

# TODO 10: Service usage analysis
# Create a dictionary that counts how many projects use each service
# Store in variable: service_counts
# Display the service usage counts

print("\n\nService Usage Analysis:")
print("-" * 60)
# Add your code here
service_counts = {}
for cid, plist in projects.items():
    for p in plist:
        service = p["service"]
        if service in service_counts:
            service_counts[service] += 1
        else:
            service_counts[service] = 1
for service, count in service_counts.items():
    print(f"{service}: {count} project(s)")

# TODO 11: Financial aggregations
# Calculate and display:
# - Total hours across all projects (store in total_hours)
# - Total budget across all projects (store in total_budget)
# - Average project budget (store in avg_budget)
# - Most expensive and least expensive projects (store in max_budget, min_budget)

print("\n\nFinancial Summary:")
print("-" * 60)
# Add your code here
total_hours = 0
total_budget = 0
all_budgets = []

for cid, plist in projects.items():
    for p in plist:
        total_hours += p["hours"]
        total_budget += p["budget"]
        all_budgets.append(p["budget"])
avg_budget = total_budget / len(all_budgets) if all_budgets else 0
max_budget = max(all_budgets) if all_budgets else 0
min_budget = min(all_budgets) if all_budgets else 0
print(f"Total Hours Across All Projects: {total_hours}")
print(f"Total Budget Across All Projects: ${total_budget}")
print(f"Average Project Budget: ${avg_budget:.2f}")
print(f"Most Expensive Project Budget: ${max_budget}")
print(f"Least Expensive Project Budget: ${min_budget}")

# TODO 12: Customer summary report
# For each customer, show:
# - Customer details
# - Number of projects
# - Total hours
# - Total budget

print("\n\nCustomer Summary Report:")
print("-" * 60)
# Add your code here
for cid, cust in customers.items():
    print(f"\nCustomer ID: {cid}")
    print(f"Company: {cust['company_name']}")
    print(f"Contact Person: {cust.get('contact_person', cust.get('Contact_person'))}")
    print(f"Email: {cust['email']}")
    print(f"Phone: {cust['phone']}")
    print(f"Industry: {cust.get('industry', 'N/A')}")
    plist = projects.get(cid, [])
    num_projects = len(plist)
    total_hours = sum(p["hours"] for p in plist)
    total_budget = sum(p["budget"] for p in plist)
    print(f"Number of Projects: {num_projects}")
    print(f"Total Project Hours: {total_hours}")
    print(f"Total Project Budget: ${total_budget}")

# TODO 13: Create rate adjustments using dictionary comprehension
# Create a new dictionary with all service rates increased by 10%
# Store in variable: adjusted_rates
# Use dictionary comprehension: adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}

print("\n\nAdjusted Service Rates (10% increase):")
print("-" * 60)
# Add your code here
adjusted_rates = {service: rate * 1.10 for service, rate in services.items()}

print(adjusted_rates)

# TODO 14: Filter customers using dictionary comprehension
# Create a dictionary of only customers who have projects
# Store in variable: active_customers
# Hint: Use the projects dictionary to check which customers have projects

print("\n\nActive Customers (with projects):")
print("-" * 60)
# Add your code here
active_customers = {cid: customers[cid] for cid in customers if cid in projects and len(projects[cid]) > 0}

print(active_customers)

# TODO 15: Create project summaries using dictionary comprehension
# Create a dictionary mapping customer IDs to their total project budgets
# Store in variable: customer_budgets
# Example result: {"C001": 25000, "C002": 15000, ...}

print("\n\nCustomer Budget Totals:")
print("-" * 60)
# Add your code here
customer_budgets = {
    cid: sum(p["budget"] for p in plist)
    for cid, plist in projects.items()
}

print(customer_budgets)

# TODO 16: Service pricing tiers using dictionary comprehension
# Create a dictionary categorizing services as "Premium" (>= 200), "Standard" (100-199), or "Basic" (< 100)
# Store in variable: service_tiers
# Use conditional expressions in the comprehension

print("\n\nService Pricing Tiers:")
print("-" * 60)
# Add your code here
service_tiers = {
    service: (
        "Premium" if rate >= 200
        else "Standard" if 100 <= rate < 200
        else "Basic"
    )
    for service, rate in services.items()
}

print(service_tiers)

# TODO 17: Customer validation function
# Create a function validate_customer(customer_dict) that:
# - Checks if all required fields are present (company_name, contact_person, email, phone)
# - Returns True if valid, False otherwise
# - Use conditional logic to verify each field
# Test it on all customers and report results

print("\n\nCustomer Validation:")
print("-" * 60)
# Add your code here
def validate_customer(customer_dict):
    required_fields = ["company_name", "contact_person", "email", "phone"]
    normalized_customer = customer_dict.copy()
    if "Contact_person" in normalized_customer and "contact_person" not in normalized_customer:
        normalized_customer["contact_person"] = normalized_customer["Contact_person"]
    for field in required_fields:
        if field not in normalized_customer or not normalized_customer[field]:
            return False

    return True
for cid, cust in customers.items():
    is_valid = validate_customer(cust)
    print(f"{cid}: {'Valid' if is_valid else 'INVALID'}")

# TODO 18: Project status tracking with loops and conditionals
# Add a "status" field to each project ("active", "completed", "pending")
# Use a loop to count projects by status
# Store counts in status_counts dictionary
# Display a summary of project statuses

print("\n\nProject Status Summary:")
print("-" * 60)
# Add your code here
for cid, plist in projects.items():
    for p in plist:
        p["status"] = "active"
        status_counts = {}

for cid, plist in projects.items():
    for p in plist:
        status = p["status"]

        if status in status_counts:
            status_counts[status] += 1
        else:
            status_counts[status] = 1
for status, count in status_counts.items():
    print(f"{status.capitalize()}: {count} project(s)")

# TODO 19: Budget analysis function with aggregation
# Create a function analyze_customer_budgets(projects_dict) that:
# - Takes the projects dictionary as input
# - Uses loops to calculate total and average budget per customer
# - Returns a dictionary with customer IDs as keys and budget stats as values
# - Each value should be a dict with 'total', 'average', and 'count' keys

print("\n\nDetailed Budget Analysis:")
print("-" * 60)
# Add your code here
def analyze_customer_budgets(projects_dict):
    results = {}

    for cid, plist in projects_dict.items():
        total = sum(p["budget"] for p in plist)
        count = len(plist)
        average = total / count if count > 0 else 0

        results[cid] = {
            "total": total,
            "average": average,
            "count": count
        }

        return results
customer_budget_stats = analyze_customer_budgets(projects)
for cid, stats in customer_budget_stats.items():
    print(f"{cid}: Total=${stats['total']}, Average=${stats['average']:.2f}, Projects={stats['count']}")

# TODO 20: Service recommendation system
# Create a function recommend_services(customer_id, customers, projects, services) that:
# - Analyzes the customer's past projects
# - Identifies services they haven't used yet
# - Returns a list of recommended services based on their budget range
# - Use loops, conditionals, and dictionary operations

print("\n\nService Recommendations:")
print("-" * 60)
# Add your code here
def recommend_services(customer_id, customers, projects, services):
    # If customer has no projects, recommend all services
    if customer_id not in projects or len(projects[customer_id]) == 0:
        return list(services.keys())

    used_services = set()
    budgets = []

   
    for p in projects[customer_id]:
        used_services.add(p["service"])
        budgets.append(p["budget"])

   
    avg_budget = sum(budgets) / len(budgets)

    recommendations = []
    for service, rate in services.items():
        if service not in used_services:
            estimated_cost = rate * 20  # assume a typical 20-hour project
            if estimated_cost <= avg_budget * 1.2:  # allow 20% flexibility
                recommendations.append(service)

    return recommendations


for cid in customers:
    recs = recommend_services(cid, customers, projects, services)
    print(f"{cid} Recommendations: {recs}")
