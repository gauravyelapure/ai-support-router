def parse_output(output):
    category = ""
    priority = ""

    for line in output.split("\n"):
        if "Category" in line:
            category = line.split(":")[-1].strip()
        if "Priority" in line:
            priority = line.split(":")[-1].strip()

    return category, priority