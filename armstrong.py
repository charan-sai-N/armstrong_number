num=int(input("enter a number to check weather a number is armstrong or not: "))#33
len_num=len(str(num))
total=0
for i in str(num):
    total=int(i)**len_num + total
if total==num:
    print(num,"the number is armstrong number")
else:
    print(num,"the number is not an armstrong number")
    