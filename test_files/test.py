# import AIProcessor.AI
# print(AIProcessor.AI.Memory.gen("Привет!", "5691182950"))

def gen(prompt, userID):
  userID = str(userID)
  f = open(userID, "a")                       # Открываем файл с ником конкретного
  f.write("user:"+prompt+"\n")                # пользователя и записываем туда его
  f.close()                                   # промпт
            
  f = open(userID, "r")                       #
  fr = f.readlines()                          # Считываем данные с файла
  f.close()                                   #
  print(fr)
  messages = [{}]*len(fr)                     # Создаем словарь со всеми сообщениями
  for j in range(len(fr)):                    # пользователя и нейронки из файла
    str_ = fr[j].split(":")
    user = str_[0] # Указываем чье сообщение: Нейронки или юзера
    sum = ""
    for i in range(1, len(str_)):
      if i == 1:
        sum += str_[i]
      else:
        sum += ":"+str_[i]
    messages[j]["role"] = user    # Заполняем json
    messages[j]["content"] = sum  #
  print("1111111111111122222222222222222222222222")
  print(messages)
  print("2312312312312463541265316316236123624361523")

gen("Привет!", "5691182950")