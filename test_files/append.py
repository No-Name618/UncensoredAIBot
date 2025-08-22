a = "u: hi:123:ggg"
n = a.split(":")
print(n)
user = n[0]
sum = ""
for i in range(1, len(n)):
	if i == 1:
		sum += n[i]
	else:
		sum += ":"+n[i]
print(user)
print(sum)
