input_str=input()
result=""
for chr in input_str:
        if chr.isupper():
            result+=chr.lower()
        elif chr.islower():
            result+=chr.upper()
print("result:",result)