# 47 string Methods

string = "Hello"

# 1. casefold(): Used for string comparison, better than lower() becos of special chars
print(string.casefold())

# 2. capitalize(): Capitalize both upper & lower case strings
print(string.capitalize()) 

# 3. center(): Center a text with space or a character
print(string.center(20)) 
print(string.center(20, "*"))

# 4. count(): count occurrence of a substring in a string, starting from an index to an index
print(string.count("e")) 

# 5. encode(): encode a string to bytes
print(string.encode(encoding="utf-8")) 

# 6. endswith(): Endswith string or tuple of strings
print(string.endswith("o")) 
print(string.endswith(("l", "a")))

# 7. expandtabs(): Use to expand tabs
string = "How\tare\tyou"
print(string.expandtabs(5)) 

# 8. find(): Find a substring index within a string from a start index to end index
print(string.find("z")) # -1 (Not found)
print(string.find("H")) # 0 (Found, first index)

# 9. format(): Used for formatting strings
string = "Hello {}"
print(string.format("World"))

# 10. format_map(): Used for formatting strings with a dict
string = "Coordinates ({x}, {y})"
coord = {"x": 5, "y": 6}
print(string.format_map(coord))

# 11. index(): Find the index of a substring in a string, return error if not found. Optional 
# start and end index
string = "Hello World"
string.index("e") # 1

# 12. isalnum(): alphanumeric: return true if string contains letters or numbers, false otherwise
print(string.isalnum())

# 13. isalpha(): check that string contains alphabets only
print(string.isalpha())

# 14. isascii(): check string only contains ascii chars
print(string.isascii())

# 15. isdecimal(): Has to be an actual number in decimals
string = "123"
print(string.isdecimal()) # True

# 16. isdigit(): Any digit, even symbolic chars, evaluates to true
string = "①"
print(string.isdigit()) # true

# 17. isnumeric(): Any numeric letter, even in chinese, evaluates to true
string = "三" # number 3 in chinese
print(string.isnumeric()) # true

# 18. isidentifier(): check if a string is a reserved word in python
string = "def"
print(string.isidentifier())

# 19. islower(): check that the entire string is lowercase
string.islower()

# 20. isprintable(): check that a string is printable, example: it doesn't contain new line
string = "text\n"
print(string.isprintable())

# 21. isspace(): check that a string is a whitespace
string = " "
string.isspace() # True

# 22. istitle(): checks if a given string is a title. The first letter of each word is upper
string = "How Are You"
string.istitle() # True

# 23. isupper(): checks that all chars are uppercase
string.isupper()

# 24. join(): concatenate any number of strings
string = "-"
string.join(["Hi", "Hello"])

# 25. ljust(): Return a left-justified string of length width. Use space or specified chars
string = "text"
string.ljust(10, "*")

# 26. lower(): Return a copy of the string converted to lowercase.
string.lower()

# 27. lstrip(): Return a copy of the string with leading whitespace removed.
#If chars is given and not None, remove characters in chars instead.
string.lstrip()

# 28. maketrans(): Return a translation table usable for str.translate(). Can also accept dict
text = "Beans can be sweet"
table = text.maketrans("B", "😊")

# 29. translate(): Replace each character in the string using the given translation table.
result = text.translate(table)
print(result)

# 30. partition(): Partition the string into three parts using the given separator.
string = "a+b=c"
print(string.partition("=")) # ("a+b", "=", "c")

# 31. removeprefix(): Return a str with the given prefix string removed if present.
string.removeprefix()

# 32. removesuffix(): Return a str with the given suffix string removed if present.
string.removesuffix()

# 33. replace(): Return a copy with all occurrences of substring old replaced by new.
# can specify number of occurences to replace
string.replace()

# 34. rfind(): Return the highest index in S where substring sub is found,
# such that sub is contained within S[start:end]. Optional arguments start and end are interpreted as in slice notation.
# Return -1 on failure.
string.rfind()

# 35. rindex(): Return the highest index in S where substring sub is found,
string.rindex()

# 36. rjust(): Return a right-justified string of length width.
# Padding is done using the specified fill character (default is a space).
string.rjust()

# 37. rpartition(): Same as partition, but starts from the end of the string
string.rpartition()

# 38. rsplit(): Return a list of the substrings in the string, using sep as the separator string.
# Starts from the right, accepts maxsplit optional parameter
string.rsplit()

# 39. split(): Return a list of the substrings in the string, using sep as the separator string.
# Starts from the left, accepts maxsplit optional parameter
string.split()

# 40. rstrip(): Return a copy of the string with trailing whitespace removed.
# If chars is given and not None, remove characters in chars instead
string.rstrip()

# 41. splitlines(): Return a list of the lines in the string, breaking at line boundaries.
# Line breaks are not included in the resulting list unless keepends is given and true
string.splitlines()

# 42. startswith(): True if S starts with the specified prefix, False otherwise. Optional start & end index
string.startswith()

# 43. strip(): Return a copy of the string with leading and trailing whitespace removed.
# If chars is given and not None, remove characters in chars instead.
string.strip()

# 44. swapcase(): Convert uppercase characters to lowercase and lowercase characters to uppercase.
string.swapcase()

# 45. title(): Return a version of the string where each word is titlecased.
string.title()

# 46. upper(): Return a copy of the string converted to uppercase.
string.upper()

# 47. zfill(): Pad a numeric string with zeros on the left, to fill a field of the given width.
string.zfill()