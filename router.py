def map_department(category):
    mapping = {
        "Billing": "Finance Team",
        "Technical": "Tech Support",
        "Delivery": "Logistics Team",
        "General": "Customer Support"
    }

    return mapping.get(category, "Customer Support")