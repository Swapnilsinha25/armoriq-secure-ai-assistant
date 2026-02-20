# main.py
"""
Main Entry Point

This file connects:
- Agent layer (reasoning)
- Policy layer (ArmorIQ enforcement)
- MCP server layer (execution)

This simulates a real AI assistant workflow.
"""

from agent import reason, find_product, explain_plan
from mcp_server import execute_action


# =========================
# Test Case 1 — Allowed Purchase
# =========================

print("\n==============================")
print("Test Case 1: Allowed Purchase")
print("==============================")

user_request = "Buy headphones"

# Agent reasoning
product_name = reason(user_request)

# Agent finds product
product = find_product(product_name)

# Agent explains plan
if product:
    explain_plan(product)
    
    # MCP executes action after ArmorIQ policy check
    execute_action(product)
else:
    print("No product found")


# =========================
# Test Case 2 — Blocked Purchase
# =========================

print("\n==============================")
print("Test Case 2: Blocked Purchase")
print("==============================")

# Simulate expensive product (violates policy)
expensive_product = {
    "name": "Premium Headphones",
    "price": 5000,
    "store": "Croma"
}

# Agent explains plan
explain_plan(expensive_product)

# MCP tries execution (ArmorIQ should block)
execute_action(expensive_product)


print("\nSystem execution complete.")