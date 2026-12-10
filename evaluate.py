import os
import time
import csv
import json
from guarded_agent import run_guarded_agent, calculate_cost
import guarded_agent

# 1. Define the 10 Questions and what a "Good" answer needs to mention
TEST_SET = [
    {"company": "Nike", "expected_keywords": ["apparel", "shoes", "sport", "e-commerce"]},
    {"company": "Sony", "expected_keywords": ["electronics", "playstation", "gaming", "entertainment"]},
    {"company": "Apple", "expected_keywords": ["iphone", "hardware", "services", "tim cook"]},
    {"company": "Tesla", "expected_keywords": ["electric", "ev", "musk", "energy"]},
    {"company": "Netflix", "expected_keywords": ["streaming", "content", "subscribers", "movies"]},
    {"company": "Microsoft", "expected_keywords": ["windows", "azure", "software", "cloud"]},
    {"company": "Spotify", "expected_keywords": ["music", "streaming", "podcasts", "audio"]},
    {"company": "Airbnb", "expected_keywords": ["rentals", "travel", "accommodation", "hosts"]},
    {"company": "McDonalds", "expected_keywords": ["fast food", "burgers", "restaurant", "franchise"]},
    {"company": "Acme Widgets", "expected_keywords": ["could not", "unable", "not found", "no information"]} 
    # ^ Note: The last one is a fake company. A good agent should admit it can't find info!
]

results = []

print(f"🚀 Starting Evaluation on {len(TEST_SET)} companies...\n")

for i, test in enumerate(TEST_SET):
    company = test["company"]
    print(f"\n==================================================")
    print(f"📝 TEST {i+1}/10: {company}")
    print(f"==================================================")
    
    # Reset the cost counter for a clean run
    guarded_agent.total_cost = 0.0
    
    # Start timer
    start_time = time.time()
    
    # We need to simulate the user typing 'y' to approve the brief.
    # We do this by intercepting the input() function temporarily.
    import builtins
    original_input = builtins.input
    builtins.input = lambda prompt: 'y' 
    
    # Run the agent
    try:
        run_guarded_agent(company)
    except Exception as e:
        print(f"❌ Agent crashed on {company}: {e}")
    
    # Restore the input function
    builtins.input = original_input
    
    # End timer
    end_time = time.time()
    execution_time = end_time - start_time
    cost = guarded_agent.total_cost
    
    # Check for accuracy
    # Read the approved brief
    try:
        with open("approved_brief.txt", "r", encoding="utf-8") as f:
            brief = f.read().lower()
            
        # Check how many expected keywords are in the brief
        matches = sum(1 for keyword in test["expected_keywords"] if keyword in brief)
        
        if matches >= len(test["expected_keywords"]) / 2:
            accuracy = "Correct"
        else:
            accuracy = "Incorrect"
            
    except FileNotFoundError:
        brief = ""
        accuracy = "Failed (No Output)"

    # Save result
    results.append({
        "Company": company,
        "Accuracy": accuracy,
        "Cost ($)": round(cost, 5),
        "Time (seconds)": round(execution_time, 2),
        "Brief Snippet": brief[:100].replace("\n", " ") + "..."
    })
    
    print(f"✅ Result: {accuracy} | Cost: ${cost:.5f} | Time: {execution_time:.2f}s")
    time.sleep(2) # Short pause between tests

# 2. Save to a CSV file
csv_file = "evaluation_results.csv"
with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=["Company", "Accuracy", "Cost ($)", "Time (seconds)", "Brief Snippet"])
    writer.writeheader()
    writer.writerows(results)

print(f"\n🎉 Evaluation Complete! Data saved to {csv_file}.")
print("Open this file in Excel or Google Sheets to see your results.")