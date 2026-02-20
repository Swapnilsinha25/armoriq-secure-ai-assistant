# ArmorIQ AI Assistant — Secure Personal AI Agent

## Introduction

This project is a secure AI assistant system designed to demonstrate how autonomous AI agents can perform useful real-world tasks while remaining under strict safety control. The assistant can understand user requests, decide what action to take, and attempt execution — but only after passing through ArmorIQ’s policy enforcement layer.

The main idea behind this project is simple: AI agents should be helpful, but they must never act beyond what is allowed. ArmorIQ acts as the safety layer that ensures every action follows defined rules.

This project was built as part of the ArmorIQ Claw-n-Shield Hackathon.

---

## Problem Motivation

Modern AI agents are becoming increasingly powerful. They can make purchases, send messages, manage systems, and automate tasks. However, this power also introduces risk. If an AI agent executes an unsafe or unauthorized action, it can cause financial loss, privacy violations, or system damage.

For example, if a user allows an agent to purchase items under a certain budget, the agent must never exceed that limit.

This project demonstrates how ArmorIQ can enforce these safety constraints and ensure that the AI agent remains secure and trustworthy.

---

## What This System Does

This AI assistant performs the following steps:

1. Receives a user request from a web interface
2. Interprets the request using an agent reasoning layer
3. Finds a matching product from its internal dataset
4. Sends the action request to the ArmorIQ policy layer
5. ArmorIQ evaluates the request against defined security rules
6. If allowed, the MCP execution layer completes the action
7. If blocked, the system prevents execution and informs the user

This ensures that all actions remain safe and policy-compliant.

---

## Example Demonstration

### Allowed Scenario

User request:

Buy headphones

System behavior:

• Agent identifies the correct product
• ArmorIQ verifies policy compliance
• Execution is allowed
• Purchase is completed successfully

### Blocked Scenario

User request:

Buy laptop

System behavior:

• Agent identifies the product
• ArmorIQ detects policy violation (price exceeds budget)
• Execution is blocked
• System prevents unsafe action

This demonstrates ArmorIQ’s ability to enforce safety constraints.

---

## System Architecture

The system is designed using a modular architecture with clear separation of responsibilities:

User Interface (Web App)
↓
Agent Reasoning Layer
↓
ArmorIQ Policy Enforcement Layer
↓
MCP Execution Layer
↓
Final Result

### Layer Responsibilities

Agent Layer

Responsible for understanding user intent and selecting appropriate actions.

ArmorIQ Policy Layer

Responsible for enforcing safety rules and validating execution permissions.

MCP Execution Layer

Responsible for executing allowed actions and blocking unauthorized ones.

Web Interface

Provides a clean and user-friendly interface for interacting with the AI assistant.

---

## How ArmorIQ Protects the System

ArmorIQ acts as the security decision engine. Before any action is executed, ArmorIQ verifies whether the action follows the defined policy.

Example policy implemented:

• Allow purchases below budget limit
• Block purchases above budget limit

This ensures that the AI agent never performs unsafe or unauthorized actions.

ArmorIQ serves as the trust layer between agent decision and real-world execution.

---

## Technologies Used

Python

Flask

ArmorIQ Platform

HTML and CSS

Environment Variables for secure key handling

MCP-style architecture for safe execution

---

## Project Structure

armoriq-assistant

app.py — Web application entry point

agent.py — AI reasoning layer

policy.py — ArmorIQ policy enforcement layer

mcp_server.py — Execution layer

.env — ArmorIQ API key

templates/index.html — User interface

static/style.css — UI styling

requirements.txt — Dependencies

---

## Demo Screenshots

### Allowed Execution

![Allowed Execution](Screenshotno1.png)

### Blocked Execution

![Blocked Execution](Screenshotno2.png)

## How to Run the Project

Step 1 — Install dependencies

pip install flask python-dotenv

Step 2 — Add ArmorIQ API key

Create a .env file and add:

ARMORIQ_API_KEY=your_api_key_here

Step 3 — Start the application

python app.py

Step 4 — Open browser

[http://127.0.0.1:5000](http://127.0.0.1:5000)

You can now interact with the AI assistant.

---

## Why This Project Matters

This project demonstrates how AI systems can remain both powerful and safe.

Instead of allowing unrestricted execution, ArmorIQ ensures that every action is validated before execution.

This model can be applied to:

Financial assistants

Automation systems

Enterprise AI agents

Personal assistants

Secure autonomous systems

---

## Key Strengths of This Project

Clear separation between reasoning and execution

ArmorIQ policy enforcement integration

Transparent execution logs

User-friendly interface

Secure architecture design

Demonstrates safe AI agent behavior

---

## Future Improvements

Integration with real AI language models

Support for multiple users and policies

Integration with real APIs and services

Advanced ArmorIQ policy rules

Enhanced user interface and monitoring dashboard

---

## Conclusion

This project successfully demonstrates a secure AI agent architecture powered by ArmorIQ policy enforcement. The system proves that AI agents can be both useful and safe when proper policy controls are applied.

ArmorIQ ensures that all actions remain within defined safety boundaries, preventing unsafe execution and maintaining user trust.

This approach represents an important step toward secure autonomous AI systems.

---

## Author

Swapnil Sinha

ArmorIQ Hackathon Participant

---

Thank you for reviewing this project.
