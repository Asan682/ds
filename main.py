from telebot import TeleBot
from config import TOKEN, database
from logic import DB_Manager

bot = TeleBot(TOKEN)
db = DB_Manager(database)
db.create_tables()

user_data = {}

@bot.message_handler(commands=['start'])
def start_command(message):
    bot.send_message(message.chat.id, "Привет! Я бот-менеджер паролей! \nКоманды: /new_password для создания пароля, /show для просмотра сохраненных паролей")

@bot.message_handler(commands=['new_password']) 
def add_password_step1(message):
    bot.send_message(message.chat.id, "Введите название соцсети:")
    bot.register_next_step_handler(message, process_social_step)

def process_social_step(message):
    user_data[message.chat.id] = {'social': message.text}
    bot.send_message(message.chat.id, "Теперь введите пароль:")
    bot.register_next_step_handler(message, process_password_step)

def process_password_step(message):
    chat_id = message.chat.id
    password = message.text
    social = user_data[chat_id]['social']
    
    db.add_password(chat_id, social, password)
    
    bot.send_message(chat_id, f"Пароль для {social} сохранен!")
    del user_data[chat_id]

@bot.message_handler(commands=['show'])
def show_passwords(message):
    passwords = db.get_passwords(message.chat.id)
    if not passwords:
        bot.send_message(message.chat.id, "У вас пока нет сохраненных паролей.")
        return
    
    response = "Ваши пароли:\n"
    for social, pwd in passwords:
        response += f" **{social}**: `{pwd}`\n"
    
    bot.send_message(message.chat.id, response, parse_mode="Markdown")

if __name__ == '__main__':
    bot.infinity_polling()