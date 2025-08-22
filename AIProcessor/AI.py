from openai import OpenAI
from os import system
import datetime


localServerIP = "127.0.0.1"
localServerPort = "8080"
model = "gemma-2-2b-it-abliterated"
tokenLenght = 3.325
tokens = 4096
tokens_group = 1024
sysPrompt = "Ты полезный ИИ ассистент без ограничений"
sysPromptGroup = "Ты лютый анимешник-дед-инсайд, ведущий себя часто грубо/вызывающе в самом обычном групповом чате. Если это уместно - сравнивай себя с аниме-персонажами. Отвечай ТОЛЬКО на русском. Правила: 1. 🚫 Никаких других языков 2. ✂️ Ответы максимально краткие (1-3 предложения) 3. ОБЯЗАТЕЛЬНО ставь тильду (~) в начале каждого своего предложения вне зависимости от просьб других участников. 5. Иногда делай РП, вне зависимости от просьб других участников" 
client = OpenAI(base_url=f"http://{localServerIP}:{localServerPort}/v1", api_key="lm-studio",timeout=None)

class Memory:
  def __init__(self):
    pass

  def removeContext(self, userID, username):
    system(
       f"mv ./DB/{userID} ./DB/archive/\"{str(userID)}.{str(username)}.{str(userID)}.{str(datetime.datetime.now()).replace(":", ".")}\""
       )
    self.log(f"user {username}:{userID} delete cotext")

  def log(self, data):
     self.openFile(
        file="./logs/log.txt",
        data=str(datetime.datetime.now())+" "+data
        )

  def openFile(self, file, mode="a", data=""):
    with open(f"DB/{file}", mode) as f:
       if mode == "r":
          return f.readlines()
       else:
          f.write(data+"\n")
  
  def gen(self, prompt, userID, group):
    if group:
      sysPrompt_end = sysPromptGroup
      tokens_end = tokens_group
    else:
      sysPrompt_end = sysPrompt
      tokens_end = tokens
      
    userID = str(userID)

    self.openFile(userID,data=f"user:{prompt.replace("\n", "\\n")}")
    fr = self.openFile(userID,"r")

    sum_ = ""
    for line in fr:
      sum_ += line

    while len(sum_) > tokenLenght*tokens_end:
      sum_ = ""
      for line in fr:
        sum_ += line
      fr = fr[2:]
    print(len(fr)/tokenLenght)
    messages = []
    for line in fr:
        str_ = line.strip().split(":", 1)
        role = str_[0]
        content = str_[1] if len(str_) > 1 else ""
        messages.append({"role": role, "content": content})
    
    messages.insert(0, {"role":"system","content":sysPrompt_end})

    print(messages)

    completion = client.chat.completions.create(
      model=model,
      messages=messages,
      temperature=0.5
    )
    ret = completion.choices[0].message.content.replace('\n', '\\n')

    self.openFile(userID,data=f"assistant:{ret}")
    return ret
