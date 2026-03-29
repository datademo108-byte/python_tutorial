# 1. Case Conversion
s = "hello world"
print(s.upper())       # HELLO WORLD
print(s.lower())       # hello world
print(s.title())       # Hello World
print(s.capitalize())  # Hello world

# 2. Search and Replace
text = "Python is fun, and Python is powerful." 

print(text.index("Python"))        # 0
print(text.replace("Python", "Java"))  # Java is fun, and Java is powerful.
print(text.count("Python"))        # 2

# 3. Formatting
text = "  Python  "
print(text.strip())    # Python
print(text.lstrip())   # "Python  "
print(text.rstrip())   # "  Python"
print(text.center(20, '-')) # ----  Python  ----
print(text.ljust(20, '*'))  # Python**************
print(text.rjust(20, '*'))  # **************Python

# 4. Validation
print("Python123".isalnum())  # True
print("12345".isdigit())      # True
print("Hello".isalpha())      # True
print("   ".isspace())        # True
print("python".islower())     # True
print("PYTHON".isupper())     # True

# 5. Splitting and Joining
data = "apple,banana,grape"
print(data.split(","))             # ['apple', 'banana', 'grape']
print(data.rsplit(",", 1))         #  ['apple,banana','grape']
text = "Hello\nWorld"
print(text.splitlines())           # ['Hello', 'World']
words = ['I', 'love', 'Python']
print(" ".join(words))             # I love Python

# 6. String Checking
print("HelloWorld".startswith("Hello"))  # True
print("HelloWorld".endswith("World"))    # True

# 7. Others
print(len("Python"))     # 6
print(ord('A'))           # 65
print(chr(65))            # A
print("My name is {0} and I am {1} years old {2}".format("Alice", 25,"data")) 
# Output: My name is Alice and I am 25 years old data


