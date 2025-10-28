def convert(x):
    if not x:
        return ""
   
    current= x[0]
    count= 1
    while count < len(x) and x[count] == current:
        count += 1
    if x[0].isdigit() or x == "\\":
        return "\\"+current + str(count) + convert(x[count:])
    else:
        return current +str(count) + convert(x[count:])

x=input()
print(convert(x))