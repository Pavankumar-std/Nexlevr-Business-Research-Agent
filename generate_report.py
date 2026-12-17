
from litellm import completion
from research_tools import collect_company_research, extract_webpage

company = "Zomato"

# Official fallback source
official_url = "https://www.eternal.com/our-businesses/zomato/"

print("\nCollecting research sources...")

sources = collect_company_research(company)

# Use official webpage if search returns no sources
if not sources:
    print("\nSearch returned no results. Using official fallback source.")

    sources = [{
        "title": "Zomato - Official Eternal Website",
        "url": official_url,
        "domain": "www.eternal.com"
    }]

research_data = ""
source_list = []

for index, source in enumerate(sources, start=1):

    print(f"\nReading source {index}: {source['title']}")

    content = extract_webpage(source["url"])

    if content.startswith("UNVERIFIED:") or not content.strip():
        print("Could not retrieve this source.")
        continue

    research_data += f"""
SOURCE {index}
Title: {source['title']}
URL: {source['url']}
Content:
{content[:3000]}
"""

    source_list.append(
        f"{index}. [{source['title']}]({source['url']})"
    )

# If search results could not be extracted, try official page
if not research_data.strip():

    print("\nTrying official fallback webpage...")

    content = extract_webpage(official_url)

    if not content.startswith("UNVERIFIED:") and content.strip():

        research_data = f"""
SOURCE 1
Title: Zomato - Official Eternal Website
URL: {official_url}
Content:
{content[:3000]}
"""

        source_list = [
            f"1. [Zomato - Official Eternal Website]({official_url})"
        ]

if not research_data.strip():
    print("\nNo usable research content found.")
    raise SystemExit


prompt = f"""
You are a professional business research analyst.

Prepare a one-page business research report about {company}.

Use ONLY the information explicitly stated in the supplied research.

Include these sections:

1. Company Overview
2. Products and Services
3. Target Customers
4. Online Presence
5. Three Practical Growth Ideas
6. Facts That Could Not Be Verified

STRICT ACCURACY RULES:

- Do not use outside knowledge or assumptions.
- Do not invent company history, statistics, financial figures,
  customer numbers, or business activities.
- Every factual statement must include its source reference,
  such as [Source 1].
- Do not claim social media activity unless the source confirms it.
- Do not claim international expansion plans unless verified.
- Do not confuse recommendations with existing company activities.
- Growth ideas must be clearly labelled as recommendations.
- If customer demographics are not specified, say
  "Specific customer demographics not verified."
- If information is missing, clearly mention it.
- Do not generate placeholder URLs.
- Keep the report concise and professional.

RESEARCH SOURCES:
{research_data}
"""
