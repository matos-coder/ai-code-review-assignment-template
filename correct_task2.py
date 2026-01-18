import re

def count_valid_emails(emails):
    if not emails:
        return 0
    count = 0
    for email in emails:
        if isinstance(email, str) and re.match(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$', email):
            count += 1
    return count