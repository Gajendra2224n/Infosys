import re

def valid_age(age):
    return bool(re.fullmatch(r"^\d+$", age))

def valid_mob_no(mob_no):
    return bool(re.fullmatch(r"^\d{10}$", mob_no))

def valid_date(data):
    pattern= r"^\d{2}-\d{2}-\d{4}$|^\d{4}-\d{2}-\d{2}$|^\d{2}-\d{4}-\d{2}$"
    return bool(re.fullmatch(pattern, data))

"""what is bool ? 
bool is a data type in Python that represents a boolean value, either True or False. In this context, 
it's used to convert the result of the regular expression match into a boolean value."""

#Extract hastags
def extract_hashtags(text):
    return re.findall(r"#\w+", text)

"""what is find all?
findall is a method in the re module that returns a list of all non-overlapping matches of
 the pattern in the string."""

#testing
print("Valid age (25):", valid_age("25"))
print("Valid mobile number (1234567890):", valid_mob_no("1234567890"))
print("Valid date (2023-10-15):", valid_date("10-2023-15"))
print("Hashtags in text:", extract_hashtags("Check out #Python and #Programming!"))  