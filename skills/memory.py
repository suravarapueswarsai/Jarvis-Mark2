import json
import os

MEMORY_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "memory.json")

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}

def save_memory(memory):
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=4, ensure_ascii=False)

def remember(key, value):
    memory = load_memory()
    memory[key] = value
    save_memory(memory)
    return f"I'll remember that your {key} is {value}."

def recall(key):
    memory = load_memory()
    return f"Your {key} is {memory[key]}." if key in memory else f"I don't have anything stored about your {key}."

def remember_fact(fact):
    memory = load_memory()
    facts = memory.get("facts", [])
    if not isinstance(facts, list):
        facts = []
    if fact.lower() not in [x.lower() for x in facts]:
        facts.append(fact)
    memory["facts"] = facts
    save_memory(memory)
    return f"I'll remember that {fact}."

def recall_facts():
    facts = load_memory().get("facts", [])
    if not facts:
        return "I don't have any general memories yet."
    return "Here is what I remember. " + " ".join(f"{i}. {x}." for i, x in enumerate(facts, 1))

def forget_fact(fact):
    memory = load_memory()
    facts = memory.get("facts", [])
    for item in list(facts):
        if item.lower() == fact.lower():
            facts.remove(item)
            memory["facts"] = facts
            save_memory(memory)
            return f"I've forgotten that {fact}."
    return "I couldn't find that memory."
