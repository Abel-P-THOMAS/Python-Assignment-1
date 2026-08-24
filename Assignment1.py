string1 = "Hello "
name = input("Enter your Name: ")

result = string1 + name
print(result)

string3 = ", welcome to Python programming"
result = result + string3

print(result)

print(result[0])
print(result[-1])
print(result[:5])
print(result[-11:])
print(result[::-1])
print(result[23:29])

strM = "Python beginner tutorial"
print(strM.upper())
print(strM.lower())
print(strM.capitalize())
print(strM.count("t"))
print(strM.replace("Python", "Machine Learning"))

t1 = (10, 20, 30)
t2 = (40, 50, 60)

t_combine = t1 + t2

print(t_combine)

print(t_combine * 3)

print(t_combine[2])

print(t_combine[:3])

print(t_combine[-3:])