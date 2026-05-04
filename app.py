from classifier import classify_ticket
from router import map_department
import datetime

def process_ticket(text):
    print("\n==============================")
    print("User Input:", text)

    # 🔥 Get LLM output
    result = classify_ticket(text)

    category = result.get("category", "Unknown")
    priority = result.get("priority", "Unknown")
    reason = result.get("reason", "Not provided")

    # 🔥 Map department
    department = map_department(category)

    # 🔥 Timestamp (Logging)
    current_time = datetime.datetime.now()

    # 🔥 Final Output
    print("\nFinal Output:")
    print("Category:", category)
    print("Priority:", priority)
    print("Department:", department)
    print("Reason:", reason)
    print("Time:", current_time)

    # 🔥 Notification Simulation
    print(f"\n📩 Notifying {department}...")
    print("Ticket sent successfully!")

    # 🔥 Save log (file logging)
    with open("logs.txt", "a") as file:
        file.write(f"\n{current_time} | {text} | {category} | {priority} | {department} | {reason}")

# ---------------- INTERACTIVE MODE ----------------
if __name__ == "__main__":
    while True:
        user_input = input("\nEnter your query (or type 'exit'): ")

        if user_input.lower() == "exit":
            break

        process_ticket(user_input)