
# ==========================================
# NEXLEVR QUEST 2 - AGENT GUARDRAILS
# ==========================================

# 1. STEP LIMIT
MAX_STEPS = 5
current_steps = 0


def check_step_limit():
    global current_steps

    if current_steps >= MAX_STEPS:
        raise RuntimeError(
            "STEP LIMIT REACHED: Agent stopped."
        )

    current_steps += 1

    print(
        f"[STEP GUARDRAIL] "
        f"Step {current_steps}/{MAX_STEPS} allowed."
    )


# 2. ALLOWED TOOL LIST
ALLOWED_TOOLS = [
    "search_web",
    "extract_webpage",
    "collect_company_research"
]


def check_allowed_tool(tool_name):

    if tool_name not in ALLOWED_TOOLS:
        raise PermissionError(
            f"BLOCKED: Tool '{tool_name}' is not allowed."
        )

    print(f"[TOOL GUARDRAIL] Approved: {tool_name}")


# 3. COST CAP
# Only local Ollama models are permitted.
# Paid API calls are blocked.

COST_CAP = 0.0


def check_model_allowed(model, api_base):

    if not model.startswith("ollama_chat/"):
        raise PermissionError(
            "COST GUARDRAIL: Paid/external models are blocked."
        )

    if not api_base.startswith(
        ("http://127.0.0.1:", "http://localhost:")
    ):
        raise PermissionError(
            "COST GUARDRAIL: Only local Ollama is allowed."
        )

    print("[COST GUARDRAIL] Local model approved. Paid API budget: $0.")


# 4. HUMAN APPROVAL

def request_human_approval(action):

    print(f"\n[HUMAN APPROVAL] Requested action: {action}")

    answer = input(
        "Do you approve this action? (yes/no): "
    ).strip().lower()

    if answer != "yes":
        print("Action cancelled. Human approval not granted.")
        return False

    print("Human approval granted.")
    return True
