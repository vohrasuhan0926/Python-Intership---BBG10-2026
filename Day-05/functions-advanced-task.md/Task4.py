# 4. Filter usernames with at least 6 characters using filter() and lambda
usernames = ["riya", "suhan_v", "aman", "python_dev", "sara99", "kabir"]
valid_usernames = list(filter(lambda u: len(u) >= 6, usernames))
print("4. Valid usernames (6+ chars):", valid_usernames)