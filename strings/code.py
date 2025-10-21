# Given a lowercase string that has alphabetic characters only and no spaces, return the highest value of consonant substrings.
# Consonants are any letters of the alphabet except "aeiou".
# We shall assign the following values: a = 1, b = 2, c = 3, .... z = 26.
# For example, for the word "zodiacs", let's cross out the vowels. We get: "z o d ia cs"
# -- The consonant substrings are: "z", "d" and "cs" and the values are z = 26, d = 4 and cs = 3 + 19 = 22. The highest is 26.
# solve("zodiacs") = 26

from string import ascii_lowercase
mappings = dict(zip(ascii_lowercase, range(1, 27)))

def get_sum(st):
	return sum(mappings[c] for c in st)
	
s = "strength"
def solve(s):
	nouns = "aeiou"
	cur_sum = 0
	sub = ""
	
	for c in s:
		if c in nouns:
			cur_sum = max(cur_sum, get_sum(sub))
			sub = ""
		else:
			sub += c
	cur_sum = max(cur_sum, get_sum(sub))
	return cur_sum

# write a function that calculates the sum of similarities of a string S with each of it's suffixes.
# 'ababaa' -> 11
# 'abc' -> 3
# In the first case, the suffixes of the string are ababaa, babaa, abaa, baa, aa and a. The similarities of each of these strings with the string ababaa are 6,0,3,0,1,1 respectively. Thus the answer is 6 + 0 + 3 + 0 + 1 + 1 = 11.
# For the second case, the answer is simply 3 + 0 + 0 = 3.

def get_similiarity(st1, st2):
    count = 0
    for x, y in zip(st1, st2):
        if x == y:
            count += 1
        else:
            break
    return count

def string_suffix(string):
    total = 0
    i = 0
    while i < len(string):
        new = string[i:]
        total += get_similiarity(new, string)
        i += 1
    return total


# Reverse every other word in a given string, then return the string. Throw away any leading or trailing whitespace, 
# while ensuring there is exactly one space between each word. 
# Punctuation marks should be treated as if they are a part of the word in this kata.
# e.g reverse_alternate("I really hope it works this time...") -> I yllaer hope ti works siht time...
def reverse_alternate(s):
    s = s.split()
    for i in range(1,len(s),2):
       s[i] =s[i][::-1]
    return " ".join(s)

# In this Kata, you will be given a string with brackets and an index of an opening bracket 
# and your task will be to return the index of the matching closing bracket. 
# Both the input and returned index are 0-based. An opening brace will always have a closing brace.
#  Return -1 if there is no answer 
# solve("((1)23(45))(aB)", 0) = 10 -- the opening brace at index 0 matches the closing brace at index 10
# solve("((1)23(45))(aB)", 1) = 3 
# solve("((1)23(45))(aB)", 2) = -1 -- there is no opening bracket at index 2, so return -1
# solve("((1)23(45))(aB)", 6) = 9

def solve(st, idx):
    stack = []
    for i, c in enumerate(st):
        if c == "(":
            stack.append(i)
        elif c == ")":
            if not stack: break
            if stack.pop() == idx:
                return i
        else:
            pass
  
    return -1

# I will give you an integer (N) and a string. Break the string up into as many substrings of N as you can without spaces.
#  If there are leftover characters, include those as well.
# Example: 
# n = 5;
# st = "This is an example string";
# Return value:
# Thisi
# sanex
# ample
# strin
# g
# Return value as a string: 'Thisi'+'\n'+'sanex'+'\n'+'ample'+'\n'+'strin'+'\n'+'g'

def string_breakers(n, st): 
    st = "".join(st.split())
    res = ""
    for i in range(0, len(st), n):
        res += "{}\n".format(st[i:i+n])
    return res.rstrip()

# Better
def string_breakers(n, st):
    s = st.replace(' ', '')
    return '\n'.join(s[i:i+n] for i in range(0, len(s), n))


# Input: String which consists of two positive numbers (doubles) and exactly one operator like +, -, * or / always between these numbers.
# The string is dirty, which means that there are different characters inside too, not only numbers and the operator.
# You have to combine all digits left and right, perhaps with "." inside (doubles), and to calculate the result which has to be rounded to an integer and converted to a string at the end.
# Input: "gdfgdf234dg54gf*23oP42"
# Output: "54929268" (because 23454*2342=54929268)
def calculate_string(st): 
    for op in ["+", "-", "*", "/"]:
        if op in st:
            st = st.split(op)
            break
    
    first = "".join(x for x in st[0] if x.isdecimal() or x == ".")
    second = "".join(x for x in st[1] if x.isdecimal() or x == ".")
    return eval("str(round({} {} {}))".format(first, op, second))

# You are given an array(list) strarr of strings and an integer k. Your task is to return the first longest string consisting of k consecutive strings taken in the array.
# Examples:
# strarr = ["tree", "foling", "trashy", "blue", "abcdef", "uvwxyz"], k = 2
# Concatenate the consecutive strings of strarr by 2, we get:
# treefoling   (length 10)  concatenation of strarr[0] and strarr[1]
# folingtrashy ("      12)  concatenation of strarr[1] and strarr[2]
# trashyblue   ("      10)  concatenation of strarr[2] and strarr[3]
# blueabcdef   ("      10)  concatenation of strarr[3] and strarr[4]
# abcdefuvwxyz ("      12)  concatenation of strarr[4] and strarr[5]
# Two strings are the longest: "folingtrashy" and "abcdefuvwxyz".
# The first that came is "folingtrashy" so 
# longest_consec(strarr, 2) should return "folingtrashy".

def longest_consec(strarr, k):
    n = len(strarr)
    if n == 0 or k > n or k <= 0:
        return ""
    
    longest = ''
    lent = 0
    
    def get_consec(arr):
        return "".join(arr)
    
    for i, st in enumerate(strarr):
        consec_arr = get_consec(strarr[i:i+k])
        consec_arr_len = len(consec_arr)
        if consec_arr_len > lent:
            lent = consec_arr_len
            longest = consec_arr
    return longest

# In this Kata, you will be given an array of strings and your task is to remove all consecutive duplicate letters from each string in the array.
# For example:
# dup(["abracadabra","allottee","assessee"]) = ["abracadabra","alote","asese"].
# dup(["kelless","keenness"]) = ["keles","kenes"].
# Strings will be lowercase only, no spaces. See test cases for more examples.

def remove(st):
    new = ''
    prev = ''
    for c in st:
        if prev == c:
            ...
        else:
            new += c
        prev = c
    return new
        
    
def dup(arry):
    return [remove(st) for st in arry]


# Write a function which takes numbers num1 and num2 and returns 1 if there is a straight triple of a number at 
# any place in num1 and also a straight double of the same number in num2.
# triple_double(451999277, 41177722899) == 1
# num1 has straight triple 999s and num2 has straight double 99s
# triple_double(1222345, 12345) == 0
# num1 has straight triple 2s but num2 has only a single 2
def triple_double(num1, num2):
    return any([i * 3 in str(num1) and i * 2 in str(num2) for i in '0123456789'])


# Write a method that takes a string as an argument and groups the number of time each 
# character appears in the string as a hash sorted by the highest number of occurrences.
# The characters should be sorted alphabetically e.g:
# get_char_count("cba") == {1: ["a", "b", "c"]}
# get_char_count("Mississippi") ==  {4: ["i", "s"], 2: ["p"], 1: ["m"]}
# get_char_count("Hello. Hello? HELLO!")  ==  {6: ["l"], 3: ["e", "h", "o"]}
# get_char_count("aaa...bb...c!") ==  {3: ["a"], 2: ["b"], 1: ["c"]}


def get_char_count(s):
    from collections import Counter
    from operator import itemgetter
    
    cc = Counter(s.lower())
    d = {}
    for k,v in cc.items():
        val = d.get(v, [])
        if k.isalnum():
            val.append(k)
            d[v] = sorted(val)
    return dict(sorted(d.items(), key=itemgetter(0), reverse=True))

# Create a function that takes a string and separates it into a sequence of letters.
# The array will be formatted as so:
# sep_str("Just Live Life Man")
# [['J','L','L','M']
# ,['u','i','i','a']
# ,['s','v','f','n']
# ,['t','e','e','']]

def sep_str(st: str): 
    st_arr = st.split()  #["Just", "Live", "Life", "Man"]
    max_str_len = max(st_arr, key=len)
    res = [[] for _ in max_str_len]
    for st in st_arr:
        for i in range(len(max_str_len)):
            try:
                val = st[i]
            except Exception:
                val = ""
            res[i].append(val)   
    return res
# or 
from itertools import zip_longest

def sep_str(st):
    return [list(cs) for cs in zip_longest(*st.split(), fillvalue='')]



# If a chunk represents an integer such as the sum of the cubes of its digits is divisible by 2,
# reverse that chunk; otherwise rotate it to the left by one position. Put together these modified 
# chunks and return the result as a string.
# If sz is <= 0 or if str is empty return ""
# sz is greater (>) than the length of str it is impossible to take a chunk of size sz hence return "".
# Examples:
# revrot("123456987654", 6) --> "234561876549"
# revrot("123456987653", 6) --> "234561356789"
# revrot("66443875", 4) --> "44668753"

def rev_rot(strng, sz):
    str_len = len(strng)
    if (not strng) or (sz <= 0) or (sz > str_len):
        return ""

    lst_ch = []
    for i in range(0, str_len-sz+1, sz):
        c = strng[i: i+sz]
		
        if sum(int(x)**3 for x in c) % 2 == 0:
            lst_ch.append(c[::-1])
        else:
            new = c[1:] + c[0]
            lst_ch.append(new)
            
    return "".join(lst_ch)

# The word i18n is a common abbreviation of internationalization in the developer community, 
# used instead of typing the whole word and trying to spell it correctly. Similarly, a11y is an abbreviation of accessibility.
# Write a function that takes a string and turns any and all "words" (see below) within that string of length 4 or greater 
# into an abbreviation, following these rules:
# A "word" is a sequence of alphabetical characters. By this definition, any other character like a space or hyphen (eg. "elephant-ride") will split up a series of letters into two words (eg. "elephant" and "ride").
# The abbreviated version of the word should have the first letter, then the number of removed characters, then the last letter (eg. "elephant ride" => "e6t r2e").
# Example:
# abbreviate("elephant-rides are really fun!")
# //          ^^^^^^^^*^^^^^*^^^*^^^^^^*^^^*
# // words (^):   "elephant" "rides" "are" "really" "fun"
# //                123456     123     1     1234     1
# // ignore short words:               X              X

# // abbreviate:    "e6t"     "r3s"  "are"  "r4y"   "fun"
# // all non-word characters (*) remain in place
# //                     "-"      " "    " "     " "     "!"
# === "e6t-r3s are r4y fun!"


def get_abbr(w: str):
	if len(w) < 4:
		pass
	elif w.isalpha():
		w = w[0] + str(len(w[1:-1])) + w[-1]
	else:
		for c in w:
			if not c.isalpha():
				break
		w = f'{c}'.join(get_abbr(x) for x in w.split(c))
	return w

def abbreviate(st):
	return ' '.join(get_abbr(s) for s in st.split(" "))


# Write a function that counts the number of sections repeating the same word (case insensitive).
# The occurence of two or more equal words next after each other counts as one.
# Examples
# "dog cat"                  -->  0
# "dog DOG cat"              -->  1
# "apple dog cat"            -->  0
# "pineapple apple dog cat"  -->  0
# "apple apple dog cat"      -->  1
# "apple dog apple dog cat"  -->  0
# "dog dog DOG dog dog dog"  -->  1
# "dog dog dog dog cat cat"  -->  2
# "cat cat dog dog cat cat"  -->  3

def count_adjacent_pairs(st): 
	overal = 0
	prev = ""
	count = 0
	for word in [w.lower() for w in st.split()]:
		if prev == "":
			prev = word
			count = 1
		elif word == prev:
			count += 1
			prev = word
		else:
			if count >= 2:
				overal += 1
			count = 1
			prev = word
	if count >= 2:
				overal += 1
	return overal


# You are given a string of words (x), for each word within the string you need to turn the word 'inside out'. 
# By this I mean the internal letters will move out, and the external letters move toward the centre.
# If the word is even length, all letters will move. If the length is odd, you are expected to leave the 'middle' letter of the word where it is.
# An example should clarify:
# 'taxi' would become 'atix' 'taxis' would become 'atxsi'

def rotate(s):
	len_s = len(s)
	mid = len_s // 2
	if len_s <= 3:
		...
	elif len_s % 2:
		s = s[:mid][::-1] + s[mid] + s[mid + 1:][::-1]
	else:
		s = s[:mid][::-1] + s[mid:][::-1]
	return s

def inside_out(st):
    return " ".join(rotate(x) for x in st.split(" "))


# Create a function taking a positive integer between 1 and 3999 (both included) as its parameter and 
# returning a string containing the Roman Numeral representation of that integer.
# In Roman numerals 1990 is rendered: 1000=M, 900=CM, 90=XC; resulting in MCMXC. 2008 is written 
# as 2000=MM, 8=VIII; or MMVIII. 1666 uses each Roman symbol in descending order: MDCLXVI.
def solution(n):
    r = ''
    while n > 0:
        if n >= 1000:
            r += 'M'
            n -= 1000
        elif n >= 900:
            r += 'CM'
            n -= 900
        elif n >= 500:
            r += 'D'
            n -= 500
        elif n >= 400:
            r += 'CD'
            n -= 400
        elif n >= 100:
            r += 'C'
            n -= 100
        elif n >= 90:
            r += 'XC'
            n -= 90
        elif n >= 50:
            r += 'L'
            n -= 50
        elif n >= 40:
            r += 'XL'
            n -= 40
        elif n >= 10:
            r += 'X'
            n -= 10
        elif n >= 9:
            r += 'IX'
            n -= 9
        elif n >= 5:
            r += 'V'
            n -= 5
        elif n >= 4:
            r += 'IV'
            n -= 4
        elif n >= 1:
            r += 'I'
            n -= 1
    return r

def solution(n):
    roman_numerals = {1000:'M',
                      900: 'CM',
                      500: 'D',
                      400: 'CD',
                      100: 'C',
                      90: 'XC',
                      50: 'L',
                      40: 'XL',
                      10: 'X',
                      9: 'IX',
                      5: 'V',
                      4: 'IV',
                      1: 'I'
    }
    roman_string = ''
    for key in sorted(roman_numerals.keys(),reverse=True):
        while n >= key:
            roman_string += roman_numerals[key]
            n -= key
    return roman_string

# Create a function that takes a Roman numeral as its argument and returns its value as a numeric decimal integer. 
# You don't need to validate the form of the Roman numeral.
# solution('XXI') # should return 21

def solution(roman: str):
    roman_numerals = {'M':1000,
                      'CM': 900,
                      'D': 500,
                      'CD': 400,
                      'C': 100,
                      'XC': 90,
                      'L': 50,
                      'XL': 40,
                      'X': 10,
                      'IX': 9,
                      'V': 5,
                      'IV': 4,
                      'I': 1
    }
    n = 0
    for key in roman_numerals.keys():
        while roman.startswith(key):
            n += roman_numerals[key]
            roman = roman.removeprefix(key)
    return n

# Encrypt this!
# You want to create secret messages which can be deciphered by the Decipher this! kata. Here are the conditions:
# Your message is a string containing space separated words.
# You need to encrypt each word in the message using the following rules:
# The first letter must be converted to its ASCII code.
# The second letter must be switched with the last letter
# Keepin' it simple: There are no special characters in the input.
# Examples:
# encrypt_this("Hello") == "72olle"
# encrypt_this("good") == "103doo"
# encrypt_this("hello world") == "104olle 119drlo"

def encrypt(word):
    s = list(word); word_len = len(s)
    
    if word_len in [1, 2]:
        s[0] = str(ord(s[0]))

    elif word_len >= 3:
        s[0] = str(ord(s[0]))
        s[1], s[-1] = s[-1], s[1]
   
    return "".join(s)


def encrypt_this(text):
    return " ".join(encrypt(word) for word in text.split(" "))


# You are given a secret message you need to decipher. Here are the things you need to know to decipher it:
# For each word:
# the second and the last letter is switched (e.g. Hello becomes Holle)
# the first letter is replaced by its character code (e.g. H becomes 72)
# Note: there are no special characters used, only letters and spaces
# Examples
# decipherThis('72olle 103doo 100ya'); // 'Hello good day'
# decipherThis('82yade 115te 103o'); // 'Ready set go'

def decipher(word):
    s = []
    x = ''
    for c in word:
        if c.isdigit():
            x += c
        else:
            s.append(c)
    s.insert(0, x)
    word_len = len(s)
    
    if word_len in [1, 2]:
        s[0] = str(chr(int(s[0])))

    elif word_len >= 3:
        s[0] = str(chr(int(s[0])))
        s[1], s[-1] = s[-1], s[1]
   
    return "".join(s)

def decipher_this(text):
    return " ".join(decipher(word) for word in text.split(" "))


# In this kata, your goal is to write a function which will reverse the vowels in a string. Any characters
# which are not vowels should remain in their original position. Here are some examples:
# "Hello!" => "Holle!"
# "Tomatoes" => "Temotaos"
# "Reverse Vowels In A String" => "RivArsI Vewols en e Streng"
# For simplicity, you can treat the letter y as a consonant, not a vowel.

def reverse_vowels(s):
    s = list(s)
    i = 0
    j = len(s) - 1
    vowels = 'aeiouAEIOU'

    while j - i >= 1:

        if s[i] in vowels and s[j] in vowels:
            s[i], s[j] = s[j], s[i]
            i += 1
            j -= 1
        elif s[i] in vowels and s[j] not in vowels:
            j -= 1
        elif s[i] not in vowels and s[j] in vowels:
            i += 1
        else:
            i += 1
            j -= 1

    return ''.join(s)


# Consecutive Vowels
# You are given a random string of lower-case letters. Your job is to find out how many ordered and consecutive 
# vowels there are in the given string beginning from 'a'. Keep in mind that the consecutive vowel to 'u' is 'a' and the cycle continues.
# Return an integer with the length of the consecutive vowels found.
# This is better explained with a couple of examples:
# You are given the string "agrtertyfikfmroyrntbvsukldkfa". The logic is that you start from the 'a' and make your way right. 
# The next vowel is an 'e' and it is the consecutive vowel, then 'i' and so forth until you get to 'u'. If you keep moving right you 
# find 'a' which happens to be the consecutive vowel. Return 6.
# This is a slightly trickier example: you are given the string "erfaiekjudhyfimngukduo". As you move right you 
# ignore all vowels until you get to the 'a', then ignore the rest until you get to the 'e', which is the consecutive vowel, and so 
# forth until you get to the 'o'. Return 4.
# Note
# For this kata, the vowels are 'a', 'e', 'i', 'o', 'u', in that order. 'y' is not considered a vowel in this kata.

def get_the_vowels(word):
    count = 0
    csc = {"a":"e", "e":"i", "i":"o", "o":"u", "u":"a"}
    next = ''
    for c in word:
        if c == "a" and next == "":
            next = csc[c]
            count += 1
        elif c == next:
            next = csc[c]
            count += 1
    return count