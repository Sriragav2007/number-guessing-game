'''num1 = int(input("enter number : "))
choose=input("enter choose : ")
num2 = int(input("enter number : "))

if choose=="+":
    print(f"add : {num1+num2}")

elif choose=="_":
    print(f"sub : {num1-num2}")

elif choose=="*":
    print(f"multi : {num1*num2}")

elif choose=="/":
    print(f"div : {num1/num2}")

elif choose=="%":
    print(f"per : {num1%num2}")

else:
    print("number is can not calculate")'''


# print("=== Simple Calculator ===")

# while True:

#     num1 = input("enter first number : ")
#     if num1.lower() == "exit":
#         break 

#     num2 = input("enter second number : ")
#     if num2.lower() == "exiit":
#         break

#     operator = input("enter operator (+,-,*./) : ")
#     if operator.lower() == "exit":
#         break

#     try:
#         num1 = float(num1)
#         num2 = float(num2)
    
#         if operator=="+":
#             print("Result : ",num1+num2)

#         elif operator=="-":
#             print("Result : ",num1-num2)

#         elif operator=="*":
#             print("Result : ",num1*num2)

#         elif operator=="/":
#             if num2 != 0:
#                 print("Result :",num1/num2)
#             else:
#                 print("can not devide by zero")
        
#         else:
#             print("Invalid operators")

#     except valueError:
#         print("please enter valid numbers!")        


# print("calculator closed")


print("=== Simple Calculator ===")
print("Type 'sum' anytime to stop and show final total.\n")

total = 0.0  # store total of all calculations

while True:
    num1 = input("Enter first number: ")
    if num1.lower() == "sum":
        break

    operator = input("Enter operator (+, -, *, /, %): ")
    if operator.lower() == "sum":
        break

    num2 = input("Enter second number: ")
    if num2.lower() == "sum":
        break

    try:
        num1 = float(num1)
        num2 = float(num2)

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                print("❌ Cannot divide by zero!")
                continue
        elif operator == "%":
            result = num1 % num2
        else:
            print("❌ Invalid operator!")
            continue

        total += result
        print(f"✅ Result: {result}")
        print(f"Current Total: {total}\n")

    except ValueError:
        print("❌ Please enter valid numbers!\n")

print(f"\n🎯 Final Total of all results = {total}")
print("Calculator closed. 👋")
