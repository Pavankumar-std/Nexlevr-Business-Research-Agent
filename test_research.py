
from research_tools import extract_webpage

# Official Zomato business webpage
url = "https://www.eternal.com/our-businesses/zomato/"

print("\n================================")
print("   WEBPAGE EXTRACTION TEST")
print("================================\n")

content = extract_webpage(url)

if content.startswith("UNVERIFIED:"):
    print(content)
else:
    print("Webpage successfully retrieved.")
    print("\nExtracted content:\n")
    print(content[:3000])

    with open("zomato_research.txt", "w", encoding="utf-8") as file:
        file.write(content)

    print("\nResearch saved to zomato_research.txt")
