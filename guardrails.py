ALLOWED_CATEGORIES = {"Billing", "Technical", "Delivery", "General"}

def apply_fallback(result, text, threshold=60):
    category = result.get("category", "Unknown")
    confidence = result.get("confidence", 0)

    needs_review = False
    reason = result.get("reason", "")

    # invalid category
    if category not in ALLOWED_CATEGORIES:
        needs_review = True
        category = "General"
        reason = "Invalid category → routed to General"

    # low confidence
    if confidence < threshold:
        needs_review = True
        category = "General"
        reason = "Low confidence → needs review"

    # very short/vague input
    if len(text.strip()) < 5:
        needs_review = True
        category = "General"
        reason = "Input too vague"

    return {
        "category": category,
        "priority": result.get("priority", "Medium"),
        "confidence": confidence,
        "reason": reason,
        "needs_review": needs_review
    }