# match eiter batman or superman

"""import re
pattern = r"batman|superman"
text=" t havve met batman"
match = re.search(pattern, text)
print(f"found: {bool(match)}")"""

#match foo only if is followd by 'bar'

"""import re
pattern = r"foo(?=bar)"
text ="foobar"
match = re.search(pattern, text)
print(f"found: {bool(match)}")"""

#lookahead and lookbehind
import re
text="price is 100$ and $200"
pattern =r"(?<=\$)\d+"  # \$ here showing lookahead 
result = re.findall(pattern, text)
print(f"found: {result}")