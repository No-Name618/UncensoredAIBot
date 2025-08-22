fr = open("DB/TestUser").readlines()


tokenLenght = 3.325
sum_ = ""
for line in fr:
    sum_ += line

while len(sum_) > tokenLenght*4096:
    sum_ = ""
    for line in fr:
        sum_ += line
    fr = fr[2:]
print(fr)