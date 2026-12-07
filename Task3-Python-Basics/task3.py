#1.) Predicting pass/fail based on marks

#user input for marks stored in variable

marks = int(input("1.) Enter your marks: "))

#data type of marks

print("Data type of marks: ",type(marks))

#if-else statement to check pass/fail

if marks >= 40:
    print("Pass")

else:
    print("Fail")
print()


#2.) Temperature conversion for a weather AI

#user input for temperature in celsius stored in variable

temp_celsius = float(input("2.) Enter temperature in Celsius: "))

#data type of temprature

print("Data type of temprature: ", type(temp_celsius))

#conversion of temperature from celsius to fahrenheit

temp_fahrenheit = (temp_celsius * 9/5) + 32
print(f'Temperature in Fahrenheit: {temp_fahrenheit}')
print()


#3.) Age eligibility checker

#user input for age stored in variable

age = int(input("3.) Enter your age: "))

#data type of age
print("Data type of age: ", type(age))

#if else statement to check age eligibility
print()
if age >= 18:
    print("You are eligible")

else:
    print("You are not eligible")