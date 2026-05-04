from llm import ask_llm
import json

def classify_ticket(text):
    prompt = f"""
You are an expert customer support classifier.

Classify the message strictly into:

Categories:
- Billing (payments, refunds, charges)
- Technical (app errors, crashes, bugs)
- Delivery (order status, shipping issues)
- General (other queries)

Priority rules:
- High: urgent, money loss, system failure
- Medium: important but not critical
- Low: general inquiry

Also provide:
- confidence (0-100) based on how clearly the message fits one category
- reason (1 short sentence)

Return ONLY valid JSON. No extra text.

Format:
{{
    "category": "",
    "priority": "",
    "confidence": 0,
    "reason": ""
}}

Message: "{text}"
"""

    response = ask_llm(prompt)

    try:
        start = response.find("{")
        end = response.rfind("}") + 1
        json_str = response[start:end]

        return json.loads(json_str)

    except:
        return {
            "category": "Unknown",
            "priority": "Unknown",
            "confidence": 0,
            "reason": "Parsing error"
        }