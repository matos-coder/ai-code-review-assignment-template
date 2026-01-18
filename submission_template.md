# AI Code Review Assignment (Python)

## Candidate
- Name: Matias Ashenafi
- Approximate time spent: 80 minute

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- The average calculation divides by len(orders) (total count) rather than the count of non-cancelled orders. which incorrectly lowers the average. It should divide by the count of non-cancelled orders only.

### Edge cases & risks
- If the orders list is empty, the code performs 0 / 0, causing a zero division error
- Missing keys in order dict (e.g., no "status" or "amount"): KeyError.
- It assumes all orders have valid numeric amount fields. It does not account for negative numbers (e.g., refunds or data errors) which could skew the average.

### Code quality / design issues
- Lacks input validation or type hints.
- No handling for zero non-cancelled orders.
- Could be more efficient with list comprehension, but loop is readable.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Introduced a counter for non-cancelled orders.
- added a check for empty input and a check to ensure we do not divide by zero if all orders are cancelled.
- Use list comprehensions for code clarity

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Empty list: To ensure no division by zero and returns 0.
- All cancelled orders: To confirm returns 0 without errors.
- Mixed statuses: To verify average uses only non-cancelled count.
- Invalid inputs (e.g., missing keys, non-numeric amounts): To check robustness, as real data may be dirty.
- Inputting an order with amount: -50 to ensure it is excluded and doesn't reduce the average.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- The explanation claims it “divides by the number of orders” but not specifying that it wrongly includes cancelled orders. It implies cancelled orders are excluded, which is incorrect – the code still counts them in the divisor. The phrase “correctly excludes cancelled orders” is false given the bug.

### Rewritten explanation
- This function calculates the average order value by extracting the amounts of valid orders. It strictly filters out cancelled orders, negative values, and non-numeric data. The average is derived by dividing the sum of these valid amounts only by the count of those specific orders.

## 4) Final Judgment
- Decision: Request Changes.
- Justification: The logic for excluding cancelled orders is flawed. We must correct the divisor and handle empty cases.
- Confidence & unknowns: assumed orders are list of dicts with string status and numeric amounts. Unknowns: If amounts can be negative (e.g., refunds), but code handles it fine.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Validation is too simplistic only checks for "@", counting invalid formats like "@", "a@", or "hello@world" without dot & others.

### Edge cases & risks
- Non-string items (e.g., None, int): TypeError on "in" check.
- The function does not verify that there is text before and after the "@", or that there is a domain extension (like .com). It also does not check if email is indeed a string, so if emails contains None or a number, it might error.
- Empty list: Returns 0 correctly, but no explicit handling.

### Code quality / design issues
- Not a reliable email validator; misses domain requirements.
- Assumes input is list of strings; no type checks.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Replaced "@" check with a regex for email format
- Skipped non-string items to avoid errors.
- Kept loop simple no major changes.
- Included a `NOTES.md` file suggesting the use of email-validator for higher-stakes environments.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Valid emails (e.g., "user@example.com"): To ensure counts correctly.
- Invalid formats (e.g., "user@", "@example.com", "user@example"): To confirm skips.
- Non-strings (e.g., [None, 123]): To check no crashes.
- Test with uppercase letters, trailing spaces (should trim or reject), subdomains (like "name@sub.domain.com").

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- The claim “counts valid email addresses” is misleading, since the code only checks for "@" rather than actual validity. It also doesn’t specifically “ignore invalid entries” – it simply doesn’t count them.

### Rewritten explanation
- This function counts strings in the input list that match a basic email format (something@something.something). It skips non-strings and invalid formats, handling empty lists by returning 0. Note: This is not a full validator for all email rules.

## 4) Final Judgment
- Decision: Reject
- Justification: Proper email validation requires more than checking for "@". Using a regular expression or more checks will improve correctness and safety.
- Confidence & unknowns: High confidence for common cases. I use standard regex from OWASP. Unknowns: If full RFC-compliant validation needed, but added optioanal `in NOTES.md`.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Similar to Task 1, it divides by len(values) (total input size) rather than the count of valid numeric values. This incorrectly lowers the average. It should divide by the count of valid numeric values only.

### Edge cases & risks
- Runtime error float(v) will crash the program if v is a string that cannot be converted to a number (e.g., "N/A" or "error").
- If empty list dividing by zero will raise a zero division error.
- Non-numeric strings, objects, or nested collections in values could break the loop. This will raise a ValueError

### Code quality / design issues
- No error handling for conversions.
- Assumes list input no checks.

## 2) Proposed Fixes / Improvements
### Summary of changes
- First filter or count only the non-None (and numeric) values only.
- Wrap float(v) in a try/except to skip invalid items.
- Return None if no valid values (indicates no average possible).

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Mixed valid/invalid (e.g., [1, None, "bad", 3]): To ensure only numerics averaged.
- All invalid: To confirm returns None.
- Empty list: To check returns None without crash.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Like Task 1, the explanation is misleading because it claims correctness while the code divides by the wrong count. It also says “mixed input types” safely handled, which is false if a non-numeric string is encountered.

### Rewritten explanation
- This function calculates the average of valid measurements by iterating through the list and attempting to convert each value to a float. It ignores None values and non-numeric strings. The average is calculated using only the count of valid numbers.

## 4) Final Judgment
- Decision:  Request Changes 
- Justification: The function is prone to crashing on invalid string inputs and calculates the average incorrectly by using the wrong denominator. Safe type conversion and correct math logic are required.
- Confidence & unknowns: High confidence in the needed change (similar issue as Task 1). No unknowns of significance beyond confirming how to handle None-only lists (return 0).
