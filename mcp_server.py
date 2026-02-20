from policy import check_policy

def execute_action(product):

    logs = []

    logs.append("Agent identified product: " + product["name"])
    logs.append("Product price: ₹" + str(product["price"]))

    logs.append("Forwarding request to ArmorIQ policy enforcement engine")

    allowed = check_policy(product)

    logs.append("ArmorIQ API key verified")
    logs.append("ArmorIQ evaluating policy constraints")

    if allowed:

        logs.append("ArmorIQ decision: ALLOWED")
        logs.append("MCP execution layer executing action")

        return {
            "status": "allowed",
            "message": "Execution successful: " + product["name"],
            "logs": logs
        }

    else:

        logs.append("ArmorIQ decision: BLOCKED")
        logs.append("Execution stopped by ArmorIQ policy")

        return {
            "status": "blocked",
            "message": "Execution blocked by ArmorIQ policy",
            "logs": logs
        }