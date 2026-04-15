password=input("enter your password")
result= {}
digit=False
Upper=False

if len(password)>=8:
    result["length"]=True
else:
    result["length"]=False

for chars in password:
    if chars.isdigit():
        digit=True
    if chars.isupper():
        Upper=True
result["digit"]=digit

result["uppercase"]=Upper

print(result)

if all(result.values())==True:
    print("Strong Password")
else:
    print("Weak Password")





