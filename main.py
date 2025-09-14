import telebot
import json
import secretinformation

TOKEN = secretinformation.TOKEN
bot = telebot.TeleBot(TOKEN)
menu_items = [
        {"name": "Грибной суп", "price": "450 руб.", "photo": "mushroom_soup.png"},
        {"name": "Салат Цезарь", "price": "550 руб.", "photo": "caesar.png"},
        {"name": "Утка с апельсинами", "price": "700 руб.", "photo": "duck_orange.png"},
        {"name": "Бефстроганов", "price": "650 руб.", "photo": "stroganoff.png"},
        {"name": "Ризотто", "price": "500 руб.", "photo": "risotto.png"},
        {"name": "Тирамису", "price": "400 руб.", "photo": "tiramisu.png"},
        {"name": "Блины", "price": "300 руб.", "photo": "pancakes.png"},
        {"name": "Паста Карбонара", "price": "550 руб.", "photo": "carbonara.png"},
        {"name": "Гаспачо", "price": "350 руб.", "photo": "gazpacho.png"},
        {"name": "Фалафель", "price": "400 руб.", "photo": "falafel.png"}
]

@bot.message_handler(['start'])
def message_handler(message):
    bot.send_message(message.chat.id, 'привет купи еду', reply_markup=menu())

def Korzina_edit(ID, namebludo, kolbludo, pricebludo):
    save = open('save.json', 'r', encoding='UTF-8')
    jsonload = json.load(save)
    if ID in jsonload:
        slovar_polz = jsonload[ID]
        korzina = slovar_polz['korzina']
        if namebludo in korzina:
            infobludo = korzina[namebludo]
            infobludo[1] += kolbludo
            if infobludo[1] <= 0:
                del korzina[namebludo]
        else:
            korzina[namebludo] = [pricebludo, kolbludo]
    else:
        jsonload[ID] = {"Ima": "", "Telnumb": "", "Adress": "", "korzina": {namebludo: [pricebludo, kolbludo]}}
    save.close()
    save = open('save.json', 'w', encoding='UTF-8')
    json.dump(jsonload, save, indent=4, ensure_ascii=False)
    save.close()

def polz_korzina(ID):
    save = open('save.json', 'r', encoding='UTF-8')
    jsonload = json.load(save)
    if ID in jsonload:
        info = jsonload[ID]
        korzina = info['korzina']
        if korzina == {}:
            return True
        else:
            return False
    else:
        return True


def menu():
    knopki = telebot.types.ReplyKeyboardMarkup()
    korzina = telebot.types.KeyboardButton('Корзина')
    menu = telebot.types.KeyboardButton('Меню')
    zakaz = telebot.types.KeyboardButton('Оформить заказ')
    knopki.add(korzina)
    knopki.add(menu)
    knopki.add(zakaz)
    return knopki

def knopki_menu(numb_page):
    knopki = telebot.types.InlineKeyboardMarkup()
    start = numb_page * 3
    end = start + 3
    for bludo in menu_items[start:end]:
        bludo_name = bludo['name']
        bludo_price = bludo['price']
        knopka = telebot.types.InlineKeyboardButton(bludo_name + '-' + bludo_price, callback_data='menu' + '_' + bludo_name + '_' + bludo_price)
        knopki.add(knopka)
    vpered = telebot.types.InlineKeyboardButton('->', callback_data='vpravo' + '_' + str(numb_page))
    nazad = telebot.types.InlineKeyboardButton('<-', callback_data='vlevo' + '_' + str(numb_page))
    if numb_page == 0:
        knopki.add(vpered)
    elif numb_page == len(menu_items) // 3:
        knopki.add(nazad)
    else:
        knopki.add(nazad, vpered)
    return knopki

def zakaz_button():
    knopki = telebot.types.InlineKeyboardMarkup()
    podtverdit = telebot.types.InlineKeyboardButton('Подтвердить заказ', callback_data='podtverdit')
    otklonit = telebot.types.InlineKeyboardButton('Отменить заказ', callback_data='otmena')
    knopki.add(podtverdit)
    knopki.add(otklonit)
    return knopki

def polzovatel(message):
    save = open('save.json', 'r', encoding='UTF-8')
    jsonload = json.load(save)
    polz_info = jsonload[str(message.chat.id)]
    polz_info["Ima"] = message.text
    save = open('save.json', 'w', encoding='UTF-8')
    json.dump(jsonload, save, ensure_ascii=False, indent=4)
    bot.send_message(message.chat.id, 'введите свой номер телефона')
    bot.register_next_step_handler_by_chat_id(message.chat.id, numb_telephone)

def numb_telephone(message):
    save = open('save.json', 'r', encoding='UTF-8')
    jsonload = json.load(save)
    polz_info = jsonload[str(message.chat.id)]
    polz_info["Telnumb"] = message.text
    save = open('save.json', 'w', encoding='UTF-8')
    json.dump(jsonload, save, ensure_ascii=False, indent=4)
    bot.send_message(message.chat.id, 'введите свой адрес')
    bot.register_next_step_handler_by_chat_id(message.chat.id, adress)

def adress(message):
    save = open('save.json', 'r', encoding='UTF-8')
    jsonload = json.load(save)
    polz_info = jsonload[str(message.chat.id)]
    polz_info["Adress"] = message.text
    save = open('save.json', 'w', encoding='UTF-8')
    json.dump(jsonload, save, ensure_ascii=False, indent=4)
    bot.send_message(message.chat.id, 'курьер в пути')

def check(ID):
    check_out = ''
    check_price = 0
    save = open('save.json', 'r', encoding='UTF-8')
    jsonload = json.load(save)
    polz_info = jsonload[ID]
    polz_korzina = polz_info["korzina"]
    for namebludo in polz_korzina:
        bludo = polz_korzina[namebludo]
        nameprice = bludo[0]
        split = nameprice.split(' ')
        price = int(split[0])
        namekol = bludo[1]
        itogo_tovara = namekol * price
        check_out += f'{namebludo} {namekol} * {nameprice} = {itogo_tovara}\n'
        check_price += itogo_tovara
    check_out += '\nИтого: ' + str(check_price)
    return check_out

def korzina_buttons(message):
    knopki = telebot.types.InlineKeyboardMarkup()
    save = open('save.json', 'r', encoding='UTF-8')
    jsonload = json.load(save)
    polz_spis = jsonload[str(message.chat.id)]
    korzina_polz = polz_spis['korzina']
    for i in korzina_polz:
        bludo = i + ' x' + str(korzina_polz[i][1])
        knopka = telebot.types.InlineKeyboardButton(bludo, callback_data='korzina' + '_' + i)
        knopka_minus =  telebot.types.InlineKeyboardButton('-', callback_data='minus' + '_' + i)                                             
        knopka_plus = telebot.types.InlineKeyboardButton('+', callback_data='plus' + '_' + i)
        knopki.add(knopka_minus, knopka, knopka_plus)
    return knopki

def true(message):
    a = True
    return a

@bot.callback_query_handler(func=true)
def proverka(click):
    split = click.data.split('_')
    if split[0] == 'menu':
        namebludo = split[1]
        bludoprice = split[2]
        Korzina_edit(str(click.message.chat.id), namebludo, 1, bludoprice)
    if split[0] == 'plus':
        Korzina_edit(str(click.message.chat.id), split[1], 1, '550')
        bot.edit_message_text('вы в корзине', click.message.chat.id, click.message.message_id, reply_markup=korzina_buttons(click.message))
    if split[0] == 'minus':
        Korzina_edit(str(click.message.chat.id), split[1], -1, '550')
        if polz_korzina(str(click.message.chat.id)) == True:
            bot.edit_message_text('корзина пуста', click.message.chat.id, click.message.message_id)
        else:
            bot.edit_message_text('вы в корзине', click.message.chat.id, click.message.message_id, reply_markup=korzina_buttons(click.message))
    if split[0] == 'otmena':
        bot.send_message(click.message.chat.id, 'вы отменили заказ', reply_markup=korzina_buttons(click.message))
    if split[0] == 'podtverdit': 
        bot.send_message(click.message.chat.id, 'Введите имя')
        bot.register_next_step_handler_by_chat_id(click.message.chat.id, polzovatel)
    if split[0] == 'vlevo':
        numb_page = int(split[1])
        numb_page -= 1
        bot.edit_message_text('вы в меню', click.message.chat.id, click.message.message_id, reply_markup=knopki_menu(numb_page))
    if split[0] == 'vpravo':
        numb_page = int(split[1])
        numb_page += 1
        bot.edit_message_text('вы в меню', click.message.chat.id, click.message.message_id, reply_markup=knopki_menu(numb_page))

@bot.message_handler(func=true)
def proverka(message):
    if message.text == 'Меню':
        bot.send_message(message.chat.id, 'вы в меню', reply_markup=knopki_menu(0))
    if message.text == 'Корзина':
        korzina = polz_korzina(str(message.chat.id))
        if korzina == True:
            bot.send_message(message.chat.id, 'корзина пустая')
        else:
            bot.send_message(message.chat.id, 'вы в корзине', reply_markup=korzina_buttons(message))
    if message.text == 'Оформить заказ':
        korzina = polz_korzina(str(message.chat.id))
        if korzina == True:
            bot.send_message(message.chat.id, 'корзина пустая')
        else:
            bot.send_message(message.chat.id, 'вот чек\n\n' + check(str(message.chat.id)), reply_markup=zakaz_button())
        

bot.polling()
    
    
    



