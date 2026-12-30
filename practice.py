a=[10,20,30]
b=[10,20,30]
a=b
b.append(40)
print(a)
print(b)
print(id(a))
print(id(b))


h=("A", "B", "C")
print(type(h))

x=10
result = x * 2 ** 2 
print(result)


x = 8

y = 15

result = x and y

print(result)

value = 0 or 25
print(value)

user_name = ""

display_name = user_name or "Unknown"

print(display_name)

result = 2 ** 3 ** 2
print(result)