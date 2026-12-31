# s = "harry world" # Strings are immutable

# # s[0] = "R" # You cannot do this

# a = len(s)
# print(a)
# print(s.upper(), s)
# # print(s.lower())
# print(s.capitalize())
# print(s.title())
# text = " hello world "
# print(text.strip())
# print(text.lstrip())
# print(text.rstrip())

# text = "Python is fun"
# print(text.find("is"))
# print(text.replace("fun","Awesome"))

# text = "apple, banana, orange"
# fruits = text.split(",")
# print(fruits)
# new_text = " - ".join(fruits)
# print(new_text)
text = "Pyhton123"
print(text.isalpha())# Outout : false
print(text.isdigit())# Output : false
print(text.isalnum())# Output : true
print(text.isspace())# Output : false