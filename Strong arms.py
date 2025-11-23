number = int(input("Input number:"))
result = 0
temp = number
while temp!=0:
    digit = temp % 10
    result = result+digit**3
    temp = temp//10
print(result)
if number == result:
 print(number, "Is an armstrong number ")

else:
   print(number, "It is not an armstrong number ")

   
