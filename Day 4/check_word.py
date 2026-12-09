# check if the string starts with "world"

import re

pattern = r"^world"
text = "world"
match = re.match(pattern, text)
print(f"Found: {bool(match)}")

"""what is regular expression :\
^ : start of string
$ : end of string
. : any character
* : zero or more occurrences
+ : one or more occurrences
? : zero or one occurrence
[] : character class
| : OR operator
() : grouping

"""

"""A Regular Expression (Regex) is a sequence of characters that defines a search pattern.

Think of it as Ctrl + F on steroids: instead of searching for an exact word like "9876543210", you write a pattern like \d{10} to find any 10-digit number in a document.

Where Regex is Used
Validation: Checking if an email, password, or phone number follows the right format before saving it.

Data Extraction: Pulling all dates, prices, or hashtags out of messy text or log files.

Data Cleaning (Find & Replace): Removing extra spaces, stripping special characters, or masking sensitive info like card numbers.

Cross-Language: Regex syntax is almost identical across Python, SQL (REGEXP), Java, JavaScript, and text editors like VS Code.

How to Read a Regex Pattern
Take this pattern for a simple Indian vehicle number plate (like RJ14AB1234):

^[A-Z]{2}\d{2}[A-Z]{2}\d{4}$

Break it down piece by piece:

^ — Must start at the beginning of the string.

[A-Z]{2} — Exactly 2 uppercase letters (RJ).

\d{2} — Exactly 2 digits (14).

[A-Z]{2} — Exactly 2 uppercase letters (AB).

\d{4} — Exactly 4 digits (1234).

$ — Must end right here (no extra characters allowed)."""