import re

pattern = r"^[a-zA-Z0-9-]+@[a-zA-Z0-9-]+\.+[a-zA-Z0-9-]+$"

"""Explain the pattern
^ : Start of string
[a-zA-Z0-9- ]+ : One or more alphanumeric characters, hyphens, or spaces
@ : Literal @ symbol
[a-zA-Z0-9-]+ : One or more alphanumeric characters or hyphens
\.+ : One or more literal dots
[a-zA-Z0-9-]+ : One or more alphanumeric characters or hyphens
$ : End of string
"""

text = "example@example.com"
match = re.search(pattern, text)
print(f"Input: {text}")
print(f"Valid: {bool(match)}")

text="example@example.com"
match = re.search(pattern, text)
print(f"Input: {text}")
print(f"Valid: {bool(match)}")