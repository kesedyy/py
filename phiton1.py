def kwadrat(a):
    return a * a

a = int(input("number"))

print(kwadrat(a))

for i in  range(1, a + 1):
    print(f"kwadrat of{i:1} = {kwadrat(i):1}")
 