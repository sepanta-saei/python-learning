#Shorthand if

#conditional expression
'''
a = 2
b = 330
print("A") if a > b else print("B")
'''
'''
a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")
'''
'''
x = 15
y = 20
max_value = x if x > y else y
print("Maximum value:", max_value)
'''
'''
username = ""
display_name = username if username else "Guest"
print("Welcome,", display_name)
'''

#Logical Operators

# and - Returns True if both statements are true
# or - Returns True if one of the statements is true
# not - Reverses the result, returns False if the result is true

'''
#and
a = 200
b = 33
c = 500
if a > b and c > a:
  print("Both conditions are True")
'''
'''
#or
a = 200
b = 33
c = 500
if a > b or a > c:
  print("At least one of the conditions is True")
'''
'''
#not
a = 33
b = 200
if not a > b:
  print("a is NOT greater than b")
'''
'''
#Combining Multiple Operators
age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
  print("Discount applies!")
'''
'''
#Using Parentheses for Clarity
temperature = 25
is_raining = False
is_weekend = True

if (temperature > 20 and not is_raining) or is_weekend:
  print("Great day for outdoor activities!")
'''

#Python Nested If

'''
#Nested If Statements
x = 41

if x > 10:
  print("Above ten,")
  if x > 20:
    print("and also above 20!")
  else:
    print("but not above 20.")
'''
''
#Multiple Levels of Nesting
score = 85
attendance = 90
submitted = True

if score >= 60:
  if attendance >= 80:
    if submitted:
      print("Pass with good standing")
    else:
      print("Pass but missing assignment")
  else:
    print("Pass but low attendance")
else:
  print("Fail")
''