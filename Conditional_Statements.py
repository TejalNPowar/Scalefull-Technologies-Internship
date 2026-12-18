# 1.	Check if a number is positive, negative, or zero.
n=int(input("Enter a no: "))

# if n>0:
#     print("Positive no.")
# elif n<0:
#     print("Negative no.")
# else :
#     print("Zero")

# ------------------------------------------------------
# 2.	Check whether a number is even or odd.

# if n%2==0:
#     print("Even no.")
# else:
#     print("Odd no.")

# ------------------------------------------------------
# 3.	Find the greater of two numbers.
n1=int(input("Enter second no.: "))
# if n>n1:
#     print(n, "is the greater among 2 no.s")
# else :
#     print(n1, "is the greater among 2 no.s")

#---------------------------------------------------------
#4.	Find the greatest of three numbers.    
n2=int(input("Enter third no.: "))

# if n>n1:
#     if n>n2:
#         print(n, "is greater of three entered nos.")
#     else :
#         print(n2, "is grater of three entered nos.")    
# else:
#     if n1>n2:
#         print(n1,"is greater of three entered nos.")
#     else:
#         print(n2 , "is greater of three entered nos.")

# ------------------------------------------------------------------

# 5.	Check if a person is eligible to vote (age ≥ 18).
# if n>=18:
#     print("Eligible to vote")
# else:
#     print("not eligible")

# ------------------------------------------------------------
# 6.	Check whether a year is a leap year.

# if n%4==0:
#     print("leap year")
# else :
#     print("not a leap year")

# ---------------------------------------------------
# 7.	Check if a character is a vowel or consonant.

# c=input("Enter character: ")

# if c=="a" or c=="e" or c=="i" or c=="o" or c=="u":
#     print("ENtered character is vowel.")
# else:
#     print("Entered character is not vowel.")

# ------------------------------------------------------------
# 8.	Check whether a number is divisible by 5 and 11.

# if n%5==0 and n%11==0:
#     print("Entered no is divisible by both 5 and 11")
# else:
#     print("Entered no is not divisible by both 5 and 11")    

# ------------------------------------------------------------------
# 9.	Check if a number is a multiple of both 3 and 7.

# if n%3==0 and n%7==0:
#     print("Entered no is multiple of both 3 and 7")
# else:
#     print("Entered no is not multiple of both 3 and 7") 
   
# ----------------------------------------------------------------------
# 10.	Assign grades based on marks:
# a.	90–100: A
# b.	80–89: B
# c.	70–79: C
# d.	60–69: D
# e.	Below 60: F

# if n>=90 and n<=100:
#     print("Grade: A")
# elif n>=80 and n<=89:
#     print("Grade: B")
# elif n>=70 and n<=79:
#     print("Grade: C")
# elif n>=60 and n<=69:
#     print("Grade: D")
# else:
#     print("Grade: F")

# ---------------------------------------------------
# 11.	Check if a character is uppercase or lowercase.

# c=input("Enter character: ")
# t=c.upper()

# if c==t:
#     print("-Uppercase character")
# else:
#     print("-Lowercase character")

# -----------------------------------------------------
# 12.	Find whether the entered alphabet is a vowel using if-elif.

# if c=="a":
#     print("Vowel")
# elif c=="e":
#     print("Vowel")
# elif c=="i":
#     print("Vowel")
# elif c=="o":
#     print("Vowel")
# elif c=="u":
#     print("Vowel")
# else:
#     print("Consonants")

# -----------------------------------------------------------
# 13.	Check if three sides can form a triangle.

if n>0 and n1>0 and n2>0 and n+n1>n2 and n1+n2>n and n+n2>n1:
    print("Can form a triangle")
else:
    print("Nope")


