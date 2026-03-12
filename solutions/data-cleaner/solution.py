"""
The Data Cleaner — Solution
Lesson 6 Practice Exercise: Regex extraction and normalization with re module
"""

import re

records = [
    "Name: Alice Johnson | Email: alice.j@gmail.com | Phone: (555) 123-4567 | Joined: 01/15/2023",
    "Name: Bob Smith | Email: bob_smith@yahoo.com | Phone: 555.987.6543 | Joined: 03-22-2023",
    "Name: Charlie Brown | Email: charlie@outlook.com | Phone: 555 111 2222 | Joined: 2023/07/01",
    "Name: Diana Prince | Email: diana.prince@company.co.uk | Phone: (555)444-3333 | Joined: 11/30/2023",
]


# =============================================================================
# 1. extract_names
# =============================================================================

def extract_names(records):
    """
    Pattern: Name:\\s+([^|]+)
      - 'Name:\\s+' matches the label and any whitespace after the colon
      - '([^|]+)'  captures everything up to the next pipe character
      - We strip() to remove trailing spaces
    """
    return [re.search(r"Name:\s+([^|]+)", r).group(1).strip() for r in records]


# =============================================================================
# 2. extract_emails
# =============================================================================

def extract_emails(records):
    """
    Pattern: [\\w._%+-]+@[\\w.-]+\\.[a-zA-Z]{2,}
      - [\\w._%+-]+   matches the local part (letters, digits, dots, underscores, etc.)
      - @            literal @ sign
      - [\\w.-]+      matches the domain name (e.g., gmail, company)
      - \\.           literal dot
      - [a-zA-Z]{2,} matches the TLD (com, co.uk needs a second match — handled by
                     the greedy domain part which includes dots)
    Note: email regexes can get extremely complex for full RFC compliance.
    This pattern covers all realistic cases in our dataset.
    """
    pattern = r"[\w._%+-]+@[\w.-]+\.[a-zA-Z]{2,}"
    return [re.search(pattern, r).group() for r in records]


# =============================================================================
# 3. normalize_phones
# =============================================================================

def normalize_phones(records):
    """
    Step 1 — extract digits: \\d matches any digit; we collect all digits.
    Step 2 — reformat: first 3 digits, next 3, last 4 → XXX-XXX-XXXX.

    Input formats we handle:
      (555) 123-4567   →  strip parens, space, dash
      555.987.6543     →  strip dots
      555 111 2222     →  strip spaces
      (555)444-3333    →  strip paren and dash
    """
    normalized = []
    for r in records:
        # Find the phone field between "Phone: " and " | Joined"
        phone_field = re.search(r"Phone:\s+([^|]+)", r).group(1).strip()
        # Keep only digits
        digits = re.sub(r"\D", "", phone_field)   # \D = any non-digit
        # Reformat as XXX-XXX-XXXX
        formatted = f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
        normalized.append(formatted)
    return normalized


# =============================================================================
# 4. extract_dates
# =============================================================================

def extract_dates(records):
    """
    We need to match three date formats:
      MM/DD/YYYY    e.g. 01/15/2023
      MM-DD-YYYY    e.g. 03-22-2023
      YYYY/MM/DD    e.g. 2023/07/01
      YYYY-MM-DD    (not in sample but pattern covers it)

    Pattern breakdown:
      \\d{1,4}       1-4 digits (handles both MM/YYYY in first position)
      [/\\-]         separator: slash or dash
      \\d{1,2}       month or day
      [/\\-]
      \\d{2,4}       day or year

    We capture the whole match with group() — no need for capture groups.
    """
    pattern = r"\d{1,4}[/\-]\d{1,2}[/\-]\d{2,4}"
    return [re.search(pattern, r).group() for r in records]


# =============================================================================
# BONUS: parse_records
# =============================================================================

def parse_records(records):
    """
    Parse each record string into a structured dict.
    Uses the four functions above so each regex lives in one place.

    Returns a list of dicts with keys: name, email, phone, joined.
    """
    names  = extract_names(records)
    emails = extract_emails(records)
    phones = normalize_phones(records)
    dates  = extract_dates(records)

    return [
        {"name": n, "email": e, "phone": p, "joined": d}
        for n, e, p, d in zip(names, emails, phones, dates)
    ]


# =============================================================================
# Print results
# =============================================================================

print("=" * 60)
print("extract_names()")
print("=" * 60)
for name in extract_names(records):
    print(f"  {name}")

print("\n" + "=" * 60)
print("extract_emails()")
print("=" * 60)
for email in extract_emails(records):
    print(f"  {email}")

print("\n" + "=" * 60)
print("normalize_phones()  →  XXX-XXX-XXXX")
print("=" * 60)
for phone in normalize_phones(records):
    print(f"  {phone}")

print("\n" + "=" * 60)
print("extract_dates()")
print("=" * 60)
for date in extract_dates(records):
    print(f"  {date}")

print("\n" + "=" * 60)
print("BONUS: parse_records()")
print("=" * 60)
for rec in parse_records(records):
    print(f"  {rec}")
