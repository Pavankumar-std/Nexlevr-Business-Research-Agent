
from litellm import completion
from research_tools import collect_company_research, extract_webpage

from guardrails import (
    check_step_limit,
    check_allowed_tool,
    check_model_allowed,
    request_human_approval
)

# ==========================================
# CONFIGURATION
# ==========================================

company = "Zomato"

MODEL = "ollama_chat/qwen2.5:7b"
API_BASE = "http://127.0.0.1:11434"

OFFICIAL_URL = "https://www.eternal.com/our-businesses/zomato/"

OUTPUT_FILE = "zomato_business_report.md"

print("\n========================================")
print(" NEXLEVR GUARDED BUSINESS RESEARCH AGENT")
print("========================================")


# ==========================================
# GUARDRAIL 1: STEP LIMIT
# GUARDRAIL 2: ALLOWED TOOLS
# ==========================================

print("\n[1] Collecting research sources...")

check_allowed_tool("collect_company_research")
check_step_limit()

sources = collect_company_research(company)

# Official source fallback if search returns nothing.
if not sources:
    print("Search returned no results. Using official source.")

    sources = [{
        "title": "Zomato - Official Eternal Website",
        "url": OFFICIAL_URL,
        "domain": "www.eternal.com"
    }]

# Keep three sources so one step remains available
# for the official fallback if extraction fails.
sources = sources[:3]

research_data = ""
source_list = []
source_number = 0


# ==========================================
# WEBPAGE EXTRACTION
# ==========================================

for source in sources:

    print(f"\nReading source: {source['title']}")

    check_allowed_tool("extract_webpage")
    check_step_limit()

    content = extract_webpage(source["url"])

    if content.startswith("UNVERIFIED:") or not content.strip():
        print("Could not retrieve this source.")
        continue

    source_number += 1

    research_data += f"""
SOURCE {source_number}
Title: {source['title']}
URL: {source['url']}
Content:
{content[:3000]}
"""

    source_list.append(
        f"{source_number}. [{source['title']}]({source['url']})"
    )


# ==========================================
# OFFICIAL FALLBACK
# ==========================================

if not research_data.strip():

    print("\nTrying official fallback webpage...")

    check_allowed_tool("extract_webpage")
    check_step_limit()

    content = extract_webpage(OFFICIAL_URL)

    if not content.startswith("UNVERIFIED:") and content.strip():

        research_data = f"""
SOURCE 1
Title: Zomato - Official Eternal Website
URL: {OFFICIAL_URL}
Content:
{content[:3000]}
"""

        source_list = [
            f"1. [Zomato - Official Eternal Website]({OFFICIAL_URL})"
        ]

if not research_data.strip():
    print("No usable research content found.")
    raise SystemExit


# ==========================================
# GUARDRAIL 3: COST RESTRICTION
# ==========================================

print("\n[2] Checking AI model and cost restrictions...")

check_model_allowed(MODEL, API_BASE)


# ==========================================
# AI REPORT GENERATION
# ==========================================

prompt = f"""
You are a professional business research analyst.

Prepare a concise business research report about {company}.

Use ONLY information explicitly stated in the supplied research.

Include these sections:

1. Company Overview
2. Products and Services
3. Target Customers
4. Online Presence
5. Three Practical Growth Ideas (Recommendations)
6. Facts That Could Not Be Verified

STRICT ACCURACY RULES:

- Use ONLY facts explicitly stated in the supplied research.
- Never use general knowledge or assumptions.
- Treat the supplied research as the only source of truth.
- Do not use facts remembered from your training data.
- Do not invent statistics, dates, services, or company activities.
- If a statistic or claim is not explicitly present in the research, exclude it.
- Clearly distinguish Zomato from other Eternal group businesses.
- Do not mix Blinkit, District, or Hyperpure with Zomato services.
- Do not invent customer counts or restaurant numbers.
- Do not use unsupported financial figures.
- Cite factual claims using the exact source number, such as [Source 1].
- Every source number must match a SOURCE number in the supplied research.
- Never write [Source N] or invent a source number.
- If a claim has no supporting source, exclude it.
- Growth recommendations do not need citations.
- Label all suggestions as Recommendations.
- Put unavailable information under Facts That Could Not Be Verified.
- Keep the report concise, clear, and professional.

RESEARCH SOURCES:

{research_data}
"""

print("\n[3] Generating report using local Qwen model...")

response = completion(
    model=MODEL,
    messages=[
        {"role": "user", "content": prompt}
    ],
    api_base=API_BASE
)

report = response.choices[0].message.content

if not report or not report.strip():
    print("AI did not generate a report.")
    raise SystemExit


# ==========================================
# ADD ACTUAL SOURCE LINKS
# ==========================================

report += "\n\n## Sources\n\n"
report += "\n".join(source_list)

print("\nReport generated successfully.")


# ==========================================
# GUARDRAIL 4: HUMAN APPROVAL
# ==========================================

approved = request_human_approval(
    f"Save the generated {company} business report"
)

if not approved:
    print("\nReport was not saved. Human approval required.")
    raise SystemExit


# ==========================================
# SAVE REPORT AFTER APPROVAL
# ==========================================

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    file.write(report)

print(f"\nReport saved successfully: {OUTPUT_FILE}")

print("\n========================================")
print(" GUARDED AGENT EXECUTION COMPLETED")
print("========================================")

