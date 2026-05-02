from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters
)
from datetime import datetime
import logging

import socks
from telegram.request import HTTPXRequest


def main():
    # Настройка прокси (пример для SOCKS5)
    request = HTTPXRequest(
        proxy_url='https://t.me/socks?server=45.88.172.199&port=23293&user=steJBfYDx9&pass=P4gNQ652SI',  # или 'http://ваш_прокси:порт'
        connect_timeout=60.0,
        read_timeout=60.0,
    )

    application = Application.builder().token(TOKEN).request(request).build()

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

TOKEN = "8258380962:AAHImmeJ-hyOR9dYk1xc31gw87GlHkmiGyA"
CHANNEL_ID = "-1003767015477"
BOT_LINK = "https://t.me/ilovekarachbot"
BOT_SIGNATURE_HTML = "🤖 <a href='{}'>бот</a>".format(BOT_LINK)

# Полный список запрещенных слов
BAD_WORDS = [
    # Основная обсценная лексика
    "хуй", "хуи", "хуя", "хуё", "хуе", "хуй", "хуев", "хуёв", "хуёвый", "хуевый",
    "пизда", "пиздец", "пизд", "пиздю", "пиздюк", "пиздюш", "пиздён", "пиздеть",
    "ебал", "ебать", "ебан", "ебли", "ебну", "ебал", "ебат", "ебёт", "ёб", "ёба",
    "сука", "суки", "сучар", "сучен", "сучий", "сучк", "сучок",
    "бля", "бляд", "блять", "блядь", "блядина", "блядский", "блядство",
    "мудак", "мудил", "мудач", "мудозвон", "мудень", "мудёж",
    "гандон", "гондон", "гондос", "гондупес", "гонд",

    # Производные и альтернативные формы
    "ахуе", "охуе", "охуел", "охуен", "охуеть", "ахуеть", "похуй", "нихуя",
    "хуит", "хуяк", "хуяр", "хуяс", "хуясе", "хуясос", "хуясосина",
    "пиздато", "пиздануть", "распизд", "спизд", "упизд", "пиздобол",
    "еблан", "ебуч", "ебаш", "доеб", "заеб", "наеб", "объеб", "подъеб", "разъеб",
    "уеб", "выеб", "выебыв", "долбоёб", "долбаёб", "долбоеб",
    "блядина", "блядовать", "блядский", "ублюдок", "ублюдка",
    "сучка", "сучара", "сучий", "сучонок",

    # Оскорбительные выражения
    "дебил", "даун", "даунич", "дегенерат", "дебильн",
    "идиот", "идиотизм", "идиотск",
    "кретин", "кретиноид", "кретинск",
    "морал", "уёбищ", "уёбок", "уебан",
    "падла", "падлюка", "падонок",
    "пидор", "пидорас", "пидр", "педик", "педераст",
    "шлюха", "шлюшк", "проститут", "блядун", "блядью",
    "членосос", "ссанин", "залуп", "манда", "мандав",
    "жопа", "жоп", "жополиз", "жопошник",
    "засранец", "срать", "сран", "сру", "говно", "говнюк", "говен",
    "говноед", "дерьмо", "дерьмов", "дерьмищ",
    "пенис", "вагина", "секс", "сиськ", "сисек", "сиски", "сисечки",
    "трахать", "трах", "трахан", "выебать", "выебыв", "дроч", "дрочи",
    "онанизм", "оргазм", "конч", "конча", "сперм", "сперматозоид",

    # Современный сленг
    "лох", "лошара", "лошар",
    "чмо", "чмырь",
    "козел", "козлина",
    "кобыла", "кобыл",
    " скотина", "скот",
    "тупица", "тупой", "тупая",
    "придурок", "придуроч",
    "отстой", "отсто",
    "зашквар", "шквар",

    # Религиозные оскорбления
    "богомол", "бляха", "боже", "господи", "аллах", "ислам", "христ", "иуда",

    # Этнические оскорбления
    "жид", "хач", "чурк", "чурка", "ниггер", "негр", "узкоглаз", "китаез",

    # Сексуальные оскорбления
    "педофил", "педо", "насил", "изнасил", "педераст", "гомосек", "лесби",
    "пелотк", "вагин", "клитор", "член", "пизд", "сиськ", "сосочк", "попк",

    # И другие запрещенные слова
    "алкаш", "алкогол", "пьян", "наркоман", "наркот", "курил", "кур", "табак",
    "выеб", "выебыв", "выебыва", "залуп", "залупа", "манда", "мандавош", "мандавошка",
    "ссаный", "ссанина", "срака", "сраку", "сракой", "перд", "пердун", "пердеть",
    "говнюк", "говнарь", "говноед", "дерьмоед", "засранец", "засранка", "подзаборн",
    "бомж", "бомжих", "опущен", "опущенец", "гнид", "гнида", "гниды", "гнидоз",
    "выблядок", "выблюдок", "ублюдок", "ублюдка", "недонос", "недоноск", "выродок",
    "параш", "параша", "какаш", "какашка", "дерьм", "дерьмо", "экскремент", "фекал",
    "смерд", "вонюч", "воня", "сопл", "сопля", "сопляк", "залуп", "залупа", "манда",
    "мандавош", "мандавошка", "мошонк", "яйц", "яйк", "яичк", "яички", "письк", "писю",
    "писька", "член", "члена", "членосос", "сос", "соса", "соси", "отсос", "отсоси",
    "минет", "куни", "куннилингус", "анус", "анальн", "анал", "пелотк", "вагин",
    "вульв", "клитор", "оргазм", "секс", "трах", "трахну", "траха", "трахан",
    "конч", "кончи", "конча", "сперм", "сперма", "мастурб", "онанизм", "дроч",
    "дрочи", "дрочил", "дрочить", "дрочена", "дрочен", "дрочка", "фистинг", "эрекц",
    "эрекция", "оргазм", "семя", "семен", "сперматозоид", "вагин", "влагалищ", "полов",
    "член", "пенис", "фаллос", "фалос", "фалличес", "фаллоим", "эякул", "эякуляц",
    "соитие", "половой", "полово", "копул", "копуляц", "совокуп", "совокупл",
    "интим", "интимн", "проститут", "путан", "путана", "шлюх", "шлюха", "шлюшк",
    "потаск", "потаскух", "бляд", "блядь", "блядина", "блядовать", "блуд", "блудниц",
    "разврат", "развратн", "развратни", "блудлив", "блудли", "блудник", "блудница",
    "распутн", "распутни", "распутств", "проститут", "путан", "путана", "шлюх",
    "шлюха", "потаск", "потаскух", "бляд", "блядь", "блядина", "блядовать", "блуд",
    "блудниц", "разврат", "развратн", "развратни", "блудлив", "блудли", "блудник",
    "блудница", "распутн", "распутни", "распутств", "проститут", "путан", "путана",
    "шлюх", "шлюха", "потаск", "потаскух", "бляд", "блядь", "блядина", "блядовать",
    "блуд", "блудниц", "разврат", "развратн", "развратни", "блудлив", "блудли",
    "блудник", "блудница", "распутн", "распутни", "распутств"
]

ADMIN_IDS = [6916368190, 8486427592]  # ID администраторов

# Глобальные переменные
user_warnings = {}
admin_requests = {}
user_last_activity = {}
pending_approvals = {}
message_store = {}
user_published_forms = {}

# Текстовые сообщения
START_MESSAGE = '''🙌⚠️ Важная информация (прочитать обязательно)

Наш канал:
💗 @ilovekarach

🗑 Удаление постов
Если вам необходимо удалить пост — пишите в личные сообщения канала (доступ открыт) либо обращайтесь к администраторам: @dupasd, @ssd_hdd12
Пост будет удалён в срок от 1 до 24 часов (48 часов — максимальный).

🚫 Разбан (бот / чат / ТГК)
Для разбана обязательно укажите:
• название канала или бота;
• место, где требуется разбан;
• причину бана (если помните).

Пример:
Вы: «Привет, разбань пожалуйста в боте @ilovekarachbot»
Админ: «Скинь анкету, после которой тебя забанили»
После отправки анкеты — высока вероятность разбана.

То же правило действует для чатов и ТГК: опишите причину и обстоятельства бана. 🤝

📌 Наш бот: @ilovekarachbot'''
MODERATION_MESSAGE = '''⏳ Ваша анкета отправлена на модерацию. 
Обычно проверка занимает до 24 часов.'''
INFO_MESSAGE = '''ℹ️ Информация о боте:

Этот бот создан для публикации анкет в нашем канале. 
Здесь вы можете отправить свою анкету анонимно или от своего имени.

'''
RULES_MESSAGE = '''📌 Правила отправки анкет:

1️⃣ Запрещено:
   - Ссылки на сторонние ресурсы
   - Ненормативная лексика
   - Откровенные фотографии

2️⃣ Требования к фото:
   - Лица должны быть скрыты
   - без 18+

3️⃣ Дубликаты не публикуются'''


# Клавиатуры
def main_menu_keyboard(user_id=None):
    buttons = [
        [InlineKeyboardButton("📝 Написать анкету", callback_data='write_form')],
        [InlineKeyboardButton("ℹ️ Информация", callback_data='info')],
        [InlineKeyboardButton("📌 Правила", callback_data='rules')],
        [InlineKeyboardButton("⚠️ Мои предупреждения", callback_data='my_warnings')]
    ]
    if user_id and is_user_banned(user_id):
        buttons.append([InlineKeyboardButton("🔓 Запросить разблокировку", callback_data='request_unban')])
    if user_id and is_admin(user_id):
        buttons.append([InlineKeyboardButton("👑 Админ-панель", callback_data='admin_panel')])
    return InlineKeyboardMarkup(buttons)


def form_type_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("👤 Анонимно", callback_data='anonymous')],
        [InlineKeyboardButton("👥 От своего имени", callback_data='public')],
        [InlineKeyboardButton("🔙 Назад", callback_data='back')]
    ])


def admin_panel_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📨 Анкеты на модерации", callback_data='moderation_list')],
        [InlineKeyboardButton("👥 Список заблокированных", callback_data='banned_list')],
        [InlineKeyboardButton("📊 Статистика пользователей", callback_data='users_list')],
        [InlineKeyboardButton("🔙 В главное меню", callback_data='back')]
    ])


def moderation_keyboard(message_id, user_id):
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("✅ Одобрить", callback_data=f'approve_{message_id}_{user_id}'),
            InlineKeyboardButton("❌ Отклонить", callback_data=f'reject_{message_id}_{user_id}')
        ]
    ])


# Вспомогательные функции
def is_user_banned(user_id):
    return user_warnings.get(user_id, 0) >= 3


def is_admin(user_id):
    return user_id in ADMIN_IDS


def contains_bad_words(text):
    if not text:
        return False
    text_lower = text.lower()
    return any(bad_word in text_lower for bad_word in BAD_WORDS)


# Обработчики команд
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_last_activity[user_id] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if is_user_banned(user_id):
        await update.message.reply_text(
            "🚫 Вы заблокированы за нарушение правил!",
            reply_markup=main_menu_keyboard(user_id)
        )
        return

    await update.message.reply_text(
        START_MESSAGE,
        reply_markup=main_menu_keyboard(user_id)
    )


async def admin_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_admin(user_id):
        await update.message.reply_text("⛔ У вас нет прав для этой команды!")
        return

    await update.message.reply_text(
        "👑 Админ-панель",
        reply_markup=admin_panel_keyboard()
    )


# НОВАЯ КОМАНДА - /ban
async def ban_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_admin(user_id):
        await update.message.reply_text("⛔ У вас нет прав для этой команды!")
        return

    if not context.args:
        await update.message.reply_text("Использование: /ban <user_id> [причина]")
        return

    try:
        target_user_id = int(context.args[0])
        reason = " ".join(context.args[1:]) if len(context.args) > 1 else "Нарушение правил"

        # Устанавливаем 3 предупреждения (бан)
        user_warnings[target_user_id] = 3

        try:
            await context.bot.send_message(
                chat_id=target_user_id,
                text=f"🚫 Вы были заблокированы администратором. Причина: {reason}"
            )
        except Exception as e:
            logger.error(f"Не удалось уведомить пользователя: {e}")

        await update.message.reply_text(
            f"✅ Пользователь {target_user_id} заблокирован. Причина: {reason}",
            reply_markup=admin_panel_keyboard()
        )
    except ValueError:
        await update.message.reply_text("❌ Неверный формат ID пользователя")


# Обработчики сообщений
async def handle_form_content(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_data = context.user_data
    user_last_activity[user_id] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if is_user_banned(user_id):
        await update.message.reply_text(
            "🚫 Вы заблокированы за нарушение правил!",
            reply_markup=main_menu_keyboard(user_id)
        )
        return

    if 'form_type' not in user_data:
        await update.message.reply_text(
            "Пожалуйста, сначала выберите тип анкеты через меню",
            reply_markup=main_menu_keyboard(user_id)
        )
        return

    text = update.message.text or (update.message.caption if update.message.caption else "")

    if text and contains_bad_words(text):
        user_warnings[user_id] = user_warnings.get(user_id, 0) + 1
        warnings_count = user_warnings[user_id]

        if warnings_count >= 3:
            await update.message.reply_text(
                "🚫 Вы использовали запрещенные слова 3 раза и заблокированы!",
                reply_markup=main_menu_keyboard(user_id)
            )
        else:
            await update.message.reply_text(
                f"⚠️ Ваше сообщение содержит запрещенные слова!\n"
                f"Предупреждение {warnings_count}/3\n"
                "При получении 3 предупреждений вы будете заблокированы!",
                reply_markup=main_menu_keyboard(user_id)
            )

        if 'form_type' in user_data:
            del user_data['form_type']
        return

    # Сохраняем анкету для модерации
    pending_approvals[update.message.message_id] = {
        'user_id': user_id,
        'form_type': user_data['form_type'],
        'message': update.message
    }

    # Уведомляем пользователя и показываем меню
    await update.message.reply_text(
        MODERATION_MESSAGE,
        reply_markup=main_menu_keyboard(user_id)
    )

    # Отправляем админам на проверку
    for admin_id in ADMIN_IDS:
        try:
            if update.message.photo:
                sent_msg = await context.bot.send_photo(
                    chat_id=admin_id,
                    photo=update.message.photo[-1].file_id,
                    caption=f"📨 Новая анкета на модерацию\n\n{text or ''}\n\nОт: @{update.effective_user.username or update.effective_user.full_name}",
                    reply_markup=moderation_keyboard(update.message.message_id, user_id)
                )
            else:
                sent_msg = await context.bot.send_message(
                    chat_id=admin_id,
                    text=f"📨 Новая анкета на модерацию\n\n{text}\n\nОт: @{update.effective_user.username or update.effective_user.full_name}",
                    reply_markup=moderation_keyboard(update.message.message_id, user_id)
                )

            # Сохраняем связь между сообщениями
            message_store[sent_msg.message_id] = update.message.message_id
        except Exception as e:
            logger.error(f"Ошибка отправки админу: {e}")

    del user_data['form_type']


# Обработчики callback
async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    data = query.data
    user_last_activity[user_id] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Обработка действий модерации
    if data.startswith(('approve_', 'reject_')):
        await handle_moderation_action(query, context, data)
        return

    # Обработка разблокировки
    if data.startswith(('unban_', 'reject_unban_')):
        await handle_unban_action(query, context, data)
        return

    # Основные callback
    if data == 'write_form':
        if 'form_type' in context.user_data:
            del context.user_data['form_type']
        await query.edit_message_text(
            text="Выберите тип анкеты:",
            reply_markup=form_type_keyboard()
        )
    elif data in ['anonymous', 'public']:
        context.user_data['form_type'] = data
        await query.edit_message_text(
            text="✍️ Отправьте текст анкеты или фото с подписью:",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("❌ Отмена", callback_data='write_form')]
            ])
        )
    elif data == 'info':
        await query.edit_message_text(
            text=INFO_MESSAGE,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔙 Назад", callback_data='back')]
            ])
        )
    elif data == 'rules':
        await query.edit_message_text(
            text=RULES_MESSAGE,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔙 Назад", callback_data='back')]
            ])
        )
    elif data == 'my_warnings':
        warnings = user_warnings.get(user_id, 0)
        text = f"⚠️ Ваши предупреждения: {warnings}/3\n\n"
        if warnings > 0:
            text += "Чтобы снять предупреждение, обратитесь к администратору."
        await query.edit_message_text(
            text=text,
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔙 Назад", callback_data='back')]
            ])
        )
    elif data == 'request_unban':
        await handle_unban_request(query, context)
    elif data == 'admin_panel':
        if is_admin(user_id):
            await query.edit_message_text(
                "👑 Админ-панель",
                reply_markup=admin_panel_keyboard()
            )
        else:
            await query.answer("⛔ У вас нет прав доступа!", show_alert=True)
    elif data == 'moderation_list':
        await show_moderation_list(query, context)
    elif data == 'banned_list':
        await show_banned_list(query, context)
    elif data == 'users_list':
        await show_users_list(query, context)
    elif data == 'back':
        if 'form_type' in context.user_data:
            del context.user_data['form_type']
        await query.edit_message_text(
            text=START_MESSAGE,
            reply_markup=main_menu_keyboard(user_id)
        )


async def handle_moderation_action(query, context, data):
    if not is_admin(query.from_user.id):
        await query.answer("⛔ Нет прав!", show_alert=True)
        return

    parts = data.split('_')
    action = parts[0]
    original_msg_id = int(parts[1])
    target_user_id = int(parts[2])

    if original_msg_id not in pending_approvals:
        await query.edit_message_text("⚠️ Анкета уже обработана")
        return

    form_data = pending_approvals[original_msg_id]
    user_msg = form_data['message']

    if action == 'approve':
        try:
            if form_data['form_type'] == 'anonymous':
                if user_msg.photo:
                    await context.bot.send_photo(
                        chat_id=CHANNEL_ID,
                        photo=user_msg.photo[-1].file_id,
                        caption=f"📨 Новая анонимная анкета\n\n{user_msg.caption or ''}\n\n{BOT_SIGNATURE_HTML}",
                        parse_mode='HTML'
                    )
                else:
                    await context.bot.send_message(
                        chat_id=CHANNEL_ID,
                        text=f"📨 Новая анонимная анкета\n\n{user_msg.text}\n\n{BOT_SIGNATURE_HTML}",
                        parse_mode='HTML'
                    )
            else:
                await context.bot.forward_message(
                    chat_id=CHANNEL_ID,
                    from_chat_id=user_msg.chat_id,
                    message_id=user_msg.message_id
                )
                await context.bot.send_message(
                    chat_id=CHANNEL_ID,
                    text=BOT_SIGNATURE_HTML,
                    parse_mode='HTML'
                )

            # Увеличиваем счетчик опубликованных анкет
            user_published_forms[target_user_id] = user_published_forms.get(target_user_id, 0) + 1

            await context.bot.send_message(
                chat_id=target_user_id,
                text="✅ Ваша анкета была одобрена и опубликована!"
            )
            await query.edit_message_text("✅ Анкета опубликована!")
        except Exception as e:
            logger.error(f"Ошибка публикации: {e}")
            await query.edit_message_text("❌ Ошибка публикации!")

    elif action == 'reject':
        try:
            await context.bot.send_message(
                chat_id=target_user_id,
                text="❌ Ваша анкета была отклонена модератором."
            )
            await query.edit_message_text("❌ Анкета отклонена!")
        except Exception as e:
            logger.error(f"Ошибка уведомления: {e}")

    del pending_approvals[original_msg_id]


async def handle_unban_action(query, context, data):
    if not is_admin(query.from_user.id):
        await query.answer("⛔ Нет прав!", show_alert=True)
        return

    parts = data.split('_')
    action = parts[0]
    target_user_id = int(parts[-1])

    if action == 'unban':
        user_warnings[target_user_id] = 0
        try:
            await context.bot.send_message(
                chat_id=target_user_id,
                text="✅ Ваш аккаунт разблокирован администратором. Теперь вы можете снова пользоваться ботом."
            )
        except Exception as e:
            logger.error(f"Не удалось уведомить пользователя: {e}")

        await query.edit_message_text(
            f"✅ Пользователь {target_user_id} разблокирован.",
            reply_markup=admin_panel_keyboard()
        )
    else:
        try:
            await context.bot.send_message(
                chat_id=target_user_id,
                text="❌ Ваш запрос на разблокировку был отклонен администратором."
            )
        except Exception as e:
            logger.error(f"Не удалось уведомить пользователя: {e}")

        await query.edit_message_text(
            f"❌ Запрос на разблокировку пользователя {target_user_id} отклонен.",
            reply_markup=admin_panel_keyboard()
        )


async def handle_unban_request(query, context):
    user_id = query.from_user.id
    if not is_user_banned(user_id):
        await query.answer("У вас нет бана!", show_alert=True)
        return

    admin_requests[user_id] = True
    await query.edit_message_text(
        "✅ Ваш запрос на разблокировку отправлен администраторам!",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🔙 Назад", callback_data='back')]
        ])
    )

    for admin_id in ADMIN_IDS:
        try:
            await context.bot.send_message(
                chat_id=admin_id,
                text=f"🆘 Пользователь @{query.from_user.username} запрашивает разблокировку!",
                reply_markup=InlineKeyboardMarkup([
                    [
                        InlineKeyboardButton("✅ Разблокировать", callback_data=f'unban_{user_id}'),
                        InlineKeyboardButton("❌ Отклонить", callback_data=f'reject_unban_{user_id}')
                    ]
                ])
            )
        except Exception as e:
            logger.error(f"Ошибка уведомления админа: {e}")


async def show_moderation_list(query, context):
    if not is_admin(query.from_user.id):
        await query.answer("⛔ Нет прав!", show_alert=True)
        return

    if not pending_approvals:
        text = "ℹ️ Нет анкет на модерации."
    else:
        text = "📨 Анкеты на модерации:\n\n"
        for msg_id, form_data in pending_approvals.items():
            user = await context.bot.get_chat(form_data['user_id'])
            username = f"@{user.username}" if user.username else user.full_name
            text += f"ID: {msg_id}\nПользователь: {username}\nТип: {'Анонимная' if form_data['form_type'] == 'anonymous' else 'Открытая'}\n\n"

    await query.edit_message_text(
        text=text,
        reply_markup=admin_panel_keyboard()
    )


async def show_banned_list(query, context):
    if not is_admin(query.from_user.id):
        await query.answer("⛔ Нет прав!", show_alert=True)
        return

    banned_users = [uid for uid, warns in user_warnings.items() if warns >= 3]

    if not banned_users:
        text = "ℹ️ Нет заблокированных пользователей."
    else:
        text = "🔒 Заблокированные пользователи:\n\n"
        for uid in banned_users:
            try:
                user = await context.bot.get_chat(uid)
                username = f"@{user.username}" if user.username else user.full_name
                text += f"{username} (ID: {uid}) - {user_warnings[uid]} пред.\n"
            except:
                text += f"Пользователь (ID: {uid}) - {user_warnings[uid]} пред.\n"

    await query.edit_message_text(
        text=text,
        reply_markup=admin_panel_keyboard()
    )


async def show_users_list(query, context):
    if not is_admin(query.from_user.id):
        await query.answer("⛔ Нет прав!", show_alert=True)
        return

    all_users = set(user_warnings.keys()).union(set(user_last_activity.keys()))

    if not all_users:
        text = "ℹ️ Нет данных о пользователях."
    else:
        text = "📊 Список пользователей:\n\n"
        for uid in sorted(all_users):
            try:
                user = await context.bot.get_chat(uid)
                username = f"@{user.username}" if user.username else user.full_name
                warnings = user_warnings.get(uid, 0)
                published = user_published_forms.get(uid, 0)
                last_active = user_last_activity.get(uid, "неизвестно")
                if last_active != "неизвестно":
                    last_active = datetime.strptime(last_active, "%Y-%m-%d %H:%M:%S").strftime("%d.%m.%Y %H:%M")

                text += (f"👤 {username}\n"
                         f"🆔 ID: {uid}\n"
                         f"⚠️ Предупреждения: {warnings}/3\n"
                         f"📨 Опубликовано анкет: {published}\n"
                         f"🕒 Последняя активность: {last_active}\n"
                         "────────────────────\n")
            except Exception as e:
                logger.error(f"Ошибка получения информации о пользователе {uid}: {e}")
                text += (f"👤 Пользователь (недоступен)\n"
                         f"🆔 ID: {uid}\n"
                         f"⚠️ Предупреждения: {user_warnings.get(uid, 0)}/3\n"
                         f"📨 Опубликовано анкет: {user_published_forms.get(uid, 0)}\n"
                         f"🕒 Последняя активность: {user_last_activity.get(uid, 'неизвестно')}\n"
                         "────────────────────\n")

    await query.edit_message_text(
        text=text,
        reply_markup=admin_panel_keyboard()
    )


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.error(f"Ошибка: {context.error}")


# НОВАЯ КОМАНДА - /unban
async def unban_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not is_admin(user_id):
        await update.message.reply_text("⛔ У вас нет прав для этой команды!")
        return

    if not context.args:
        await update.message.reply_text("Использование: /unban <user_id>")
        return

    try:
        target_user_id = int(context.args[0])

        if user_warnings.get(target_user_id, 0) < 3:
            await update.message.reply_text(f"ℹ️ Пользователь {target_user_id} не заблокирован")
            return

        # Сбрасываем предупреждения
        user_warnings[target_user_id] = 0

        try:
            await context.bot.send_message(
                chat_id=target_user_id,
                text="✅ Ваш аккаунт был разблокирован администратором. Теперь вы можете снова пользоваться ботом."
            )
        except Exception as e:
            logger.error(f"Не удалось уведомить пользователя: {e}")

        await update.message.reply_text(
            f"✅ Пользователь {target_user_id} разблокирован",
            reply_markup=admin_panel_keyboard()
        )
    except ValueError:
        await update.message.reply_text("❌ Неверный формат ID пользователя")


def main():
    application = Application.builder().token(TOKEN).build()

    # Обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("admin", admin_command))
    application.add_handler(CommandHandler("ban", ban_command))
    application.add_handler(CommandHandler("unban", unban_command))  # НОВЫЙ ОБРАБОТЧИК


    # Обработчики сообщений
    application.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE,
        handle_form_content
    ))
    application.add_handler(MessageHandler(
        filters.PHOTO & ~filters.COMMAND & filters.ChatType.PRIVATE,
        handle_form_content
    ))

    # Обработчики callback
    application.add_handler(CallbackQueryHandler(handle_callback))

    # Обработчик ошибок
    application.add_error_handler(error_handler)

    # Запуск бота
    application.run_polling()


if __name__ == '__main__':
    main()