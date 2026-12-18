
from guardrails import (
    check_step_limit,
    check_allowed_tool,
    check_model_allowed,
    request_human_approval
)

print("\n================================")
print(" NEXLEVR GUARDRAILS TEST")
print("================================")

# TEST 1: STEP LIMIT
print("\nTEST 1: STEP LIMIT")

try:
    for i in range(6):
        check_step_limit()
except RuntimeError as error:
    print(error)


# TEST 2: ALLOWED TOOLS
print("\nTEST 2: ALLOWED TOOL LIST")

try:
    check_allowed_tool("search_web")
    check_allowed_tool("delete_database")
except PermissionError as error:
    print(error)


# TEST 3: COST CAP
print("\nTEST 3: COST CAP")

try:
    check_model_allowed(
        "ollama_chat/qwen2.5:7b",
        "http://127.0.0.1:11434"
    )

    check_model_allowed(
        "openai/gpt-4",
        "https://api.openai.com"
    )

except PermissionError as error:
    print(error)


# TEST 4: HUMAN APPROVAL
print("\nTEST 4: HUMAN APPROVAL")

approved = request_human_approval(
    "Publish the business research report"
)

print("Final approval status:", approved)

print("\n================================")
print(" GUARDRAIL TEST COMPLETED")
print("================================")
