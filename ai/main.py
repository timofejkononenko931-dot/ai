import telebot
from logic import detect_bird

# hack to change model config from keras 2->3 compliant
import h5py
f = h5py.File("keras_model.h5", mode="r+")
model_config_string = f.attrs.get("model_config")
if model_config_string.find('"groups": 1,') != -1:
    model_config_string = model_config_string.replace('"groups": 1,', '')
    f.attrs.modify('model_config', model_config_string)
    f.flush()
    model_config_string = f.attrs.get("model_config")
    assert model_config_string.find('"groups": 1,') == -1

f.close()
# Твой токен из BotFather
bot = telebot.TeleBot("8324749778:AAHBVRod_itmsGErp6ohJ7f-MLbBKQiOESU")

@bot.message_handler(commands=['start'])
def send_start_msg(msg):
    bot.send_message(msg.from_user.id, 'Приветствую тебя!')

@bot.message_handler(content_types=['photo'])
def get_photo(msg):
    # Получаем информацию о файле (берем самое лучшее качество из списка [-1])
    file_info = bot.get_file(msg.photo[-1].file_id)
    file_name = file_info.file_path.split('/')[-1]
    
    # Скачиваем и сохраняем файл
    downloaded_file = bot.download_file(file_info.file_path)
    with open(file_name, 'wb') as new_file:
        new_file.write(downloaded_file)
        
    bot.send_message(msg.from_user.id, 'Твоя фотография принята')
    a,b = detect_bird(file_name)
    bot.send_message(msg.from_user.id, f'На фотографии изображен {a} с точностью {b:.2%}')

bot.infinity_polling()