def count_ips(ips):
    """Return a dictionary mapping each IP to how many times it appears."""
    counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def most_frequent(counts):
    """Return a tuple of (ip, count) for the highest count."""
    top_ip = ""
    top_count = 0
    for ip in sorted(counts):
        if counts[ip] > top_count:
            top_ip = ip
            top_count = counts[ip]
    return (top_ip, top_count)


line = input("IP addresses: ").strip()
if line == "":
    print("No addresses.")
else:
    ips = line.split()
    counts = count_ips(ips)
    print("Total:", len(ips))
    print("Unique:", len(counts))
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    ip, count = most_frequent(counts)
    print(f"Most frequent: {ip} ({count})")