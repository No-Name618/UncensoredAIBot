import telebot
import random
from AIProcessor.AI import *

bot = telebot.TeleBot('TOKEN')
memory = Memory()

@bot.message_handler(commands=['start'])
def main(message):
    if message.chat.id>0:
        bot.send_message(message.chat.id,'Привет! я бот для решения задач :)')
        #bot.send_message(message.chat.id, message)
@bot.message_handler(commands=['anigilate'])
def main(message):
    if message.chat.id>0:
        memory.removeContext(message.chat.id, message.chat.username)
        bot.send_message(message.chat.id,'Контекст был успешно очищен!')
        #bot.send_message(message.chat.id, message)

import re
import uuid

CODE_RE = re.compile(r"```[\s\S]*?```")

def sanitizeText(text: str) -> str:
    code_blocks = CODE_RE.findall(text)
    placeholders = [f"CB{uuid.uuid4().hex}{i}CB" for i in range(len(code_blocks))]

    for ph, block in zip(placeholders, code_blocks):
        text = text.replace(block, ph, 1)

    text = re.sub(r"[*>#-]+", "", text)
    text = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", text)

    for ph, block in zip(placeholders, code_blocks):
        text = text.replace(ph, block, 1)

    return text


@bot.message_handler()
def info(message):
    if message.chat.id<0:
        if message.text[0:21] == '@UncensoredAIGemmaBot':
            memory.log(message.from_user.username + ":" + "chatID:"+ str(message.chat.id)+":ChatTitle:"+message.chat.title +":userID:"+str(message.from_user.id) + ":" +message.text)
            # bot.send_message(message.chat.id, message.text+str(message.chat.id))
            text = memory.gen(message.text[21::], message.chat.id, True)
            print (text)
            text=text.replace("\\n", "\n")
            # print({text})
            text = sanitizeText(text)
            bot.reply_to(message, text)
            # print(message.chat.username)
        else:
            if random.randint(0,50)==5:
                print(message.text)
                memory.log(message.from_user.username + ":" + "chatID:"+ str(message.chat.id)+":ChatTitle:"+message.chat.title +":userID:"+str(message.from_user.id) + ":" +message.text)
                # bot.send_message(message.chat.id, message.text+str(message.chat.id))
                text = memory.gen(message.text, message.chat.id, True)
                text=text.replace("\\n", "\n")
                text = sanitizeText(text)
                # print({text})
                bot.reply_to(message, text)
    else:
        memory.log(message.chat.username + ":" + str(message.chat.id) +": " +message.text)
        # bot.send_message(message.chat.id, message.text+str(message.chat.id))
        text = memory.gen(message.text, message.chat.id, False)
        text=text.replace("\\n", "\n")
        # print({text})
        bot.reply_to(message, text)
        # print(message.chat.username)


bot.polling(none_stop=True)
