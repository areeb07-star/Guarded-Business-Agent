import os
import json
from groq import Groq
from ddgs import DDGS
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# --- GUARDRAIL 1: ALLOWED-TOOL LIST ---
ALLOWED_TOOLS = {"search_web", "scrape_website"} 

# --- GUARDRAIL 2: COST CAP ---
MAX_COST_USD = 0.05 
total_cost = 0.0

def calculate_cost(input_tokens, output_tokens):
    input_cost = (input_tokens / 1_000_000) * 0.15
    output_cost = (output_tokens / 1_000_000) * 0.60
    return input_cost + output_cost

# --- TOOLS ---
def search_web(query: str):
    print(f"🔍 [Tool Called]: Searching web for '{query}'...")
    try:
        results = DDGS().text(query, max_results=3)
        return json.dumps([{"title": r['title'], "href": r['href'], "body": r['body']} for r in results])
    except Exception as e:
        return f"Search failed: {e}"

def scrape_website(url: str):
    print(f"🌐 [Tool Called]: Scraping {url}...")
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        text = ' '.join(soup.stripped_strings)
        return text[:2000]
    except Exception as e:
        return f"Scrape failed: {e}"

tools = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the web for information about a company.",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "scrape_website",
            "description": "Read the contents of a specific website URL.",
            "parameters": {
                "type": "object",
                "properties": {"url": {"type": "string"}},
                "required": ["url"]
            }
        }
    }
]

# --- THE AGENT LOOP WITH GUARDRAILS ---
def run_guarded_agent(company_name):
    global total_cost
    print(f"\n🚀 Starting GUARDED Research Agent for: {company_name}\n")
    
    messages = [
        {"role": "system", "content": "You are a strict and efficient Business Research Agent. Use the provided tools to research the company. Do not repeat searches. Once you find a highly relevant URL, scrape it immediately. Your final output MUST be a 1-page brief with: 1. What they sell, 2. Target customers, 3. Online presence, 4. Three growth ideas. Cite sources using [Source: URL]."},
        {"role": "user", "content": f"Research this company: {company_name}"}
    ]

    MAX_STEPS = 5
    tool_call_failed = False

    for iteration in range(MAX_STEPS):
        print(f"🧠 [Agent Thinking - Step {iteration + 1}/{MAX_STEPS}]...")
        
        if total_cost >= MAX_COST_USD:
            print(f"🛑 [GUARDRAIL TRIGGERED]: Cost cap of ${MAX_COST_USD} reached! Stopping agent.")
            return

        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                tools=tools,
                tool_choice="auto",
                temperature=0.2
            )
            
            input_tokens = response.usage.prompt_tokens
            output_tokens = response.usage.completion_tokens
            step_cost = calculate_cost(input_tokens, output_tokens)
            total_cost += step_cost
            print(f"   💰 Step Cost: ${step_cost:.5f} | Total Cost: ${total_cost:.5f}")

            response_message = response.choices[0].message
            messages.append(response_message)

            if response_message.tool_calls:
                for tool_call in response_message.tool_calls:
                    function_name = tool_call.function.name
                    
                    if function_name not in ALLOWED_TOOLS:
                        print(f"⛔ [GUARDRAIL TRIGGERED]: Agent tried to use unauthorized tool '{function_name}'. Blocking.")
                        messages.append({
                            "tool_call_id": tool_call.id,
                            "role": "tool",
                            "name": function_name,
                            "content": "Error: You do not have permission to use this tool."
                        })
                        continue

                    function_args = json.loads(tool_call.function.arguments)
                    
                    if function_name == "search_web":
                        function_response = search_web(query=function_args.get("query"))
                    elif function_name == "scrape_website":
                        function_response = scrape_website(url=function_args.get("url"))

                    messages.append({
                        "tool_call_id": tool_call.id,
                        "role": "tool",
                        "name": function_name,
                        "content": function_response,
                    })
            else:
                final_brief = response_message.content
                
                # GUARDRAIL 4: Human Approval Step
                print("\n📝 --- PROPOSED BRIEF --- 📝\n")
                print(final_brief)
                print("\n----------------------------------------")
                
                approval = input("🚦 [GUARDRAIL TRIGGERED]: Do you approve publishing this brief? (y/n): ")
                
                if approval.lower() == 'y':
                    with open("approved_brief.txt", "w", encoding="utf-8") as f:
                        f.write(final_brief)
                    print("\n✅ Brief APPROVED and saved to 'approved_brief.txt'.")
                else:
                    print("\n❌ Brief REJECTED by human. Agent stopping.")
                return
                
        except Exception as e:
            print(f"\n❌ API Error: {e}")
            print("⚠️ Model hallucinated a tool call. Breaking loop to force final brief...")
            tool_call_failed = True
            break # Break out of the loop to go to the fallback

    # --- FALLBACK: If it hits the step limit OR crashes, force the text generation ---
    if not tool_call_failed:
        print("\n🛑 [GUARDRAIL TRIGGERED]: Step limit reached before completion. Forcing final brief...")
    else:
        print("\n🛑 [GUARDRAIL TRIGGERED]: Forcing final brief due to error...")
    
    # Create a fresh prompt with NO tools to force text generation
    messages.append({"role": "user", "content": "You have reached the maximum steps. Stop researching immediately. Based ONLY on the information you have already gathered, write the 1-page brief now."})
    
    try:
        final_response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages,
            temperature=0.2
        )
        final_brief = final_response.choices[0].message.content
        
        print("\n📝 --- PROPOSED BRIEF --- 📝\n")
        print(final_brief)
        print("\n----------------------------------------")
        
        approval = input("🚦 [GUARDRAIL TRIGGERED]: Do you approve publishing this brief? (y/n): ")
        if approval.lower() == 'y':
            with open("approved_brief.txt", "w", encoding="utf-8") as f:
                f.write(final_brief)
            print("\n✅ Brief APPROVED and saved to 'approved_brief.txt'.")
        else:
            print("\n❌ Brief REJECTED by human. Agent stopping.")
            
    except Exception as e:
        print(f"\n❌ Failed to generate final brief: {e}")

if __name__ == "__main__":
    company = input("Enter a company name to research: ")
    if company.strip():
        run_guarded_agent(company)