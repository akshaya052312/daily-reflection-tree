"""
Daily Reflection Tree — CLI Agent
Loads reflection-tree.json and walks the tree deterministically.
No LLM calls. No external libraries. Pure stdlib only.
"""

import json
import os
import sys
import re


# ─────────────────────────────────────────────
# LOAD TREE
# ─────────────────────────────────────────────

def load_tree(path: str) -> dict:
    """Load tree JSON and return a node_id -> node dict."""
    if not os.path.exists(path):
        print(f"[ERROR] Tree file not found: {path}")
        sys.exit(1)
    with open(path, "r", encoding="utf-8") as f:
        nodes = json.load(f)
    return {node["id"]: node for node in nodes}


# ─────────────────────────────────────────────
# STATE
# ─────────────────────────────────────────────

def make_state() -> dict:
    """Initialize empty session state."""
    return {
        "answers": {},       # node_id -> chosen option string
        "tallies": {         # axis -> pole -> count
            "axis1": {"internal": 0, "external": 0, "growth": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"altrocentric": 0, "self": 0},
        },
        "signals": [],       # ordered list of signals fired
    }


def apply_signal(signal: str, state: dict) -> None:
    """Increment tally counters based on a signal tag."""
    if not signal:
        return
    state["signals"].append(signal)

    mapping = {
        "axis1:internal":      ("axis1", "internal"),
        "axis1:external":      ("axis1", "external"),
        "axis1:control":       ("axis1", "internal"),   # control → leans internal
        "axis1:mindset":       ("axis1", "growth"),
        "axis2:contribution":  ("axis2", "contribution"),
        "axis2:entitlement":   ("axis2", "entitlement"),
        "axis2:orientation":   None,                    # neutral opener
        "axis3:altrocentric":  ("axis3", "altrocentric"),
        "axis3:selfvsothers":  ("axis3", "self"),
        "axis3:scope":         None,                    # neutral opener
    }
    entry = mapping.get(signal)
    if entry:
        axis, pole = entry
        state["tallies"][axis][pole] += 1


def dominant(axis: str, state: dict) -> str:
    """Return the dominant pole for a given axis."""
    poles = state["tallies"].get(axis, {})
    if not poles or all(v == 0 for v in poles.values()):
        return "balanced"
    return max(poles, key=lambda k: poles[k])


# ─────────────────────────────────────────────
# TEXT INTERPOLATION
# ─────────────────────────────────────────────

def interpolate(text: str, state: dict) -> str:
    """
    Replace {node_id.answer} with the stored answer for that node.
    Replace {axis1.dominant}, {axis2.dominant}, {axis3.dominant} with computed values.
    """
    # Replace {axisN.dominant}
    for axis in ("axis1", "axis2", "axis3"):
        text = text.replace(f"{{{axis}.dominant}}", dominant(axis, state))

    # Replace {node_id.answer}
    for match in re.findall(r"\{([^}]+)\.answer\}", text):
        answer = state["answers"].get(match, "[unknown]")
        text = text.replace("{" + match + ".answer}", answer)

    return text


# ─────────────────────────────────────────────
# ROUTING HELPERS
# ─────────────────────────────────────────────

def find_child(node_id: str, tree: dict) -> str | None:
    """Return the first child node ID of the given node (by parentId)."""
    for nid, node in tree.items():
        parent = node.get("parentId")
        # parentId can be a string or a list (multi-parent decision nodes)
        if isinstance(parent, list):
            if node_id in parent:
                return nid
        elif parent == node_id:
            return nid
    return None


def route_decision(node: dict, state: dict) -> str:
    """
    Resolve a decision node to its next node ID.
    Decision nodes route based on the answer stored for their parent question.
    Falls back to 'default' if no match found.
    """
    routing = node.get("routing", {})

    # If only a default key, use it directly
    if list(routing.keys()) == ["default"]:
        return routing["default"]

    # Otherwise look up the most recent question answer that matches a routing key
    for nid, answer in reversed(list(state["answers"].items())):
        if answer in routing:
            return routing[answer]

    # Fall back to default if present
    if "default" in routing:
        return routing["default"]

    print(f"[WARN] Decision node '{node['id']}' could not route. Dumping state.")
    return None


# ─────────────────────────────────────────────
# DISPLAY HELPERS
# ─────────────────────────────────────────────

DIVIDER = "─" * 60

def print_divider():
    print(f"\n{DIVIDER}")

def print_text(text: str, state: dict):
    print(f"\n{interpolate(text, state)}")

def prompt_continue():
    input("\n  [ Press Enter to continue ] ")

def prompt_choice(options: list) -> str:
    """Display numbered options and return the selected option string."""
    print()
    for i, opt in enumerate(options, 1):
        print(f"  {i}. {opt}")
    while True:
        raw = input("\n  Your choice (enter a number): ").strip()
        if raw.isdigit():
            idx = int(raw)
            if 1 <= idx <= len(options):
                return options[idx - 1]
        print(f"  Please enter a number between 1 and {len(options)}.")


# ─────────────────────────────────────────────
# NODE HANDLERS
# ─────────────────────────────────────────────

def handle_start(node: dict, state: dict, tree: dict) -> str:
    print_divider()
    print_text(node["text"], state)
    input("\n  [ Press Enter to begin ] ")
    return find_child(node["id"], tree)


def handle_question(node: dict, state: dict, tree: dict) -> str:
    print_divider()
    print_text(node["text"], state)
    options = node.get("options", [])
    chosen = prompt_choice(options)
    state["answers"][node["id"]] = chosen
    apply_signal(node.get("signal", ""), state)
    return node["routing"].get(chosen)


def handle_decision(node: dict, state: dict, tree: dict) -> str:
    # Decision nodes are invisible to the user
    return route_decision(node, state)


def handle_reflection(node: dict, state: dict, tree: dict) -> str:
    print_divider()
    print(f"\n  ✦  Reflection")
    print_text(node["text"], state)
    apply_signal(node.get("signal", ""), state)
    prompt_continue()
    return find_child(node["id"], tree)


def handle_bridge(node: dict, state: dict, tree: dict) -> str:
    print_divider()
    print_text(node["text"], state)
    input("\n  [ Press Enter to continue ] ")
    return node.get("target") or find_child(node["id"], tree)


def handle_summary(node: dict, state: dict, tree: dict) -> str:
    print_divider()
    print(f"\n  ◈  Your Reflection Summary")
    print_text(node["text"], state)
    apply_signal(node.get("signal", ""), state)

    # Print axis breakdown
    print("\n  — What today's session captured —")
    for axis, label in [("axis1", "Locus (Agency)"), ("axis2", "Orientation"), ("axis3", "Radius of Concern")]:
        d = dominant(axis, state)
        tallies = state["tallies"][axis]
        tally_str = "  |  ".join(f"{k}: {v}" for k, v in tallies.items() if v > 0)
        print(f"  {label}: {d.upper()}  [ {tally_str if tally_str else 'neutral'} ]")

    prompt_continue()
    return find_child(node["id"], tree)


def handle_end(node: dict, state: dict, tree: dict) -> str:
    print_divider()
    print_text(node["text"], state)
    print(f"\n{DIVIDER}\n")
    return None


# ─────────────────────────────────────────────
# MAIN LOOP
# ─────────────────────────────────────────────

HANDLERS = {
    "start":      handle_start,
    "question":   handle_question,
    "decision":   handle_decision,
    "reflection": handle_reflection,
    "bridge":     handle_bridge,
    "summary":    handle_summary,
    "end":        handle_end,
}


def run(tree_path: str):
    tree = load_tree(tree_path)
    state = make_state()

    # Find the start node
    start_node = next((n for n in tree.values() if n["type"] == "start"), None)
    if not start_node:
        print("[ERROR] No 'start' node found in tree.")
        sys.exit(1)

    print(f"\n{DIVIDER}")
    print("  DAILY REFLECTION TREE")
    print(f"{DIVIDER}")

    current_id = start_node["id"]
    visited = set()

    while current_id:
        if current_id in visited and current_id != "d_1_outcome":
            # Safety guard against infinite loops
            print(f"[ERROR] Loop detected at node '{current_id}'. Stopping.")
            break
        visited.add(current_id)

        node = tree.get(current_id)
        if not node:
            print(f"[ERROR] Node '{current_id}' not found in tree.")
            break

        handler = HANDLERS.get(node["type"])
        if not handler:
            print(f"[WARN] Unknown node type '{node['type']}' at '{current_id}'. Skipping.")
            current_id = find_child(current_id, tree)
            continue

        current_id = handler(node, state, tree)


# ─────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    # Resolve tree path relative to this script's location
    script_dir = os.path.dirname(os.path.abspath(__file__))
    default_tree = os.path.join(script_dir, "..", "tree", "reflection-tree.json")

    tree_path = sys.argv[1] if len(sys.argv) > 1 else default_tree
    run(tree_path)