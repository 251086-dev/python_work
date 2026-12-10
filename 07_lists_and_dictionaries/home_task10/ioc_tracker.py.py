# Track indicators of compromise (IOCs) in a login log.

ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


def failed_events():
    """Return a list of the FAILED tuples of LOG."""
    failed = []
    for time, status, user, ip in LOG:
        if status == "FAILED":
            failed.append((time, status, user, ip))
    return failed


def count_by_ip(events):
    """Return a dictionary mapping each IP to its number of events."""
    counts = {}
    for time, status, user, ip in events:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def users_of(events):
    """Return a set of the user names in events."""
    users = set()
    for time, status, user, ip in events:
        users.add(user)
    return users


def group_by_user(events):
    """Return a dictionary mapping each user to a list of IPs."""
    by_user = {}
    for time, status, user, ip in events:
        if user not in by_user:
            by_user[user] = []
        if ip not in by_user[user]:
            by_user[user].append(ip)
    return by_user


def top_ip(counts):
    """Return (ip, count) with the largest count in sorted order."""
    if not counts:
        return None
    best_ip = ""
    best_count = -1
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)


def show_summary():
    """Print overall event totals and users with failures."""
    failed = failed_events()
    all_ips = set()
    for time, status, user, ip in LOG:
        all_ips.add(ip)
    failed_users = sorted(users_of(failed))
    print("Events:", len(LOG))
    print("Failed:", len(failed))
    print("Unique IPs:", len(all_ips))
    print("Users with failures:", ", ".join(failed_users))


def show_counts():
    """Print failed counts per IP, alerts, and the top IP."""
    failed = failed_events()
    counts = count_by_ip(failed)
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    best_ip, best_count = top_ip(counts)
    print(f"Top: {best_ip} ({best_count})")


def show_user(user):
    """Print a user's failure count and source IPs."""
    target = user.strip().lower()
    failed = failed_events()
    grouped = group_by_user(failed)

    matched_user = ""
    for name in grouped:
        if name.lower() == target:
            matched_user = name
            break

    if matched_user == "":
        print(f"No failures for {target}.")
    else:
        fail_total = 0
        for time, status, event_user, ip in failed:
            if event_user == matched_user:
                fail_total = fail_total + 1
        ips = grouped[matched_user]
        print(f"{matched_user}: {fail_total} failures from {', '.join(ips)}")


def show_blocked():
    """Print block-listed IPs seen in LOG."""
    seen_ips = set()
    for time, status, user, ip in LOG:
        seen_ips.add(ip)
    found = sorted(seen_ips & BLOCKLIST)
    print("Block-listed IPs seen:", ", ".join(found))


def watch(ip):
    """Add an IP to the watchlist and print its event count."""
    target = ip.strip()
    if target in watchlist:
        print("Already watched.")
    else:
        watchlist.add(target)
        event_count = 0
        for time, status, user, event_ip in LOG:
            if event_ip == target:
                event_count = event_count + 1
        print(f"Watching {target}: {event_count} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))


def show_menu():
    """Print the IOC Tracker menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


show_menu()
while True:
    choice = input("Choice: ").strip().lower()
    if choice == "q":
        print("Bye.")
        break
    elif choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        username = input("User: ")
        show_user(username)
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        ip = input("IP: ")
        watch(ip)
    else:
        print("Unknown choice.")