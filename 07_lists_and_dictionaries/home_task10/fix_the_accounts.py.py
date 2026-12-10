EVENTS = [("sara", "OK"), ("admin", "FAILED"), ("root", "FAILED"),
          ("admin", "FAILED"), ("sara", "FAILED"), ("admin", "OK"),
          ("omar", "OK")]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""
    # semantic: start counts outside the loop so it does not reset every time
    counts = {}
    for user, status in events:
        if status == "FAILED":
            # runtime: use get() so a new user starts at 0 instead of KeyError
            counts[user] = counts.get(user, 0) + 1
    return counts


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""
    locked = []
    for user in counts:
        # semantic: at least limit means >= instead of >
        if counts[user] >= limit:
            locked.append(user)
    # semantic: sort() changes the list in place and returns None, so return locked
    locked.sort()
    return locked


def all_users(events):
    """Return the set of every user in events."""
    users = set()
    for user, status in events:
        # semantic: user is the first item in each tuple, not status
        users.add(user)
    return users


counts = count_failures(EVENTS)
for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")
print("Locked:", ", ".join(locked_users(counts)))
users = all_users(EVENTS)
print("Users:", len(users))
print("Never failed:", ", ".join(sorted(users - set(counts))))