SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}


def describe(port):
    """Return the service name for a port or unknown."""
    return SERVICES.get(port, "unknown")


known = []
unknown = []

while True:
    entry = input("Port (or done): ").strip()
    if entry == "done":
        break
    if not entry.isdigit():
        print("Not a number.")
        continue

    port = int(entry)
    service = describe(port)
    print(f"{port}: {service}")
    if port in SERVICES:
        known.append(port)
    else:
        unknown.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print("Unknown ports:", sorted(unknown))