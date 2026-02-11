import os

import shutil
from datetime import datetime
from pathlib import Path
from aiogram.types import FSInputFile

import logging

from db.crud.site import add_site
from utlis.wget_script_win import copy_site, zip_site


from aiogram import Router, F, Bot
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, LabeledPrice, \
    PreCheckoutQuery
from dotenv import load_dotenv

from db.crud.payment import add_payment
from handlers.config import prices, token_price

from db.crud.user import get_tokens, get_sub, get_user, change_or_add_language, add_sub, add_tokens, reduce_tokens

from languages import texts, keyboards
from languages.keyboards import get_pay_keyboard

load_dotenv()

YOOTOKEN = os.getenv("YOOTOKEN")

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

router = Router()


@router.message(CommandStart())
async def start(message: Message):

    tg_id = message.from_user.id

    user = await get_user(tg_id)

    if not user:
        text = "Choose language / Выберите язык"


        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="English", callback_data="lang_en")
                ],
                [
                    InlineKeyboardButton(text="Русский", callback_data="lang_ru")
                ],
                [
                    InlineKeyboardButton(text="Português", callback_data="lang_pt")
                ],
                [
                    InlineKeyboardButton(text="Français", callback_data="lang_fr")
                ],
                [
                    InlineKeyboardButton(text="Italiano", callback_data="lang_it")
                ]
            ]
        )
        await message.answer(text, reply_markup=keyboard)

    else:
        lang = user.language if user.language else 'en'
        if lang == 'en':
            text = texts.main_menu_text['en']
        elif lang == 'ru':
            text = texts.main_menu_text['ru']
        elif lang == 'pt':
            text = texts.main_menu_text['pt']
        elif lang == 'fr':
            text = texts.main_menu_text['fr']
        else:
            text = texts.main_menu_text['it']

        keyboard = await keyboards.get_main_menu_keyboard(lang)

        await message.answer(text, reply_markup=keyboard)

@router.callback_query(F.data == 'main')
async def main_page(callback: CallbackQuery):

    tg_id = callback.from_user.id

    user = await get_user(tg_id)

    if not user:
        text = "Choose language / Выберите язык"


        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(text="English", callback_data="lang_en")
                ],
                [
                    InlineKeyboardButton(text="Русский", callback_data="lang_ru")
                ],
                [
                    InlineKeyboardButton(text="Português", callback_data="lang_pt")
                ],
                [
                    InlineKeyboardButton(text="Français", callback_data="lang_fr")
                ],
                [
                    InlineKeyboardButton(text="Italiano", callback_data="lang_it")
                ]
            ]
        )
        await callback.message.answer(text, reply_markup=keyboard)

    else:
        lang = user.language if user.language else 'en'
        if lang == 'en':
            text = texts.main_menu_text['en']
        elif lang == 'ru':
            text = texts.main_menu_text['ru']
        elif lang == 'pt':
            text = texts.main_menu_text['pt']
        elif lang == 'fr':
            text = texts.main_menu_text['fr']
        else:
            text = texts.main_menu_text['it']

        keyboard = await keyboards.get_main_menu_keyboard(lang)

        await callback.message.answer(text, reply_markup=keyboard)




@router.callback_query(F.data.startswith("lang_"))
async def lang_callback(callback: CallbackQuery):
    lang = callback.data.split("_")[1]
    if lang == 'en':
        text = texts.main_menu_text['en']
    elif lang == 'ru':
        text = texts.main_menu_text['ru']
    elif lang == 'pt':
        text = texts.main_menu_text['pt']
    elif lang == 'fr':
        text = texts.main_menu_text['fr']
    else:
        text = texts.main_menu_text['it']

    keyboard = await keyboards.get_main_menu_keyboard(lang)

    await change_or_add_language(callback.from_user.id, lang)

    await callback.message.edit_text(text, reply_markup=keyboard)

@router.callback_query(F.text == "main")
async def main(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    if lang == 'en':
        text = texts.main_menu_text['en']
    elif lang == 'ru':
        text = texts.main_menu_text['ru']
    elif lang == 'pt':
        text = texts.main_menu_text['pt']
    elif lang == 'fr':
        text = texts.main_menu_text['fr']
    else:
        text = texts.main_menu_text['it']

    keyboard = await keyboards.get_main_menu_keyboard(lang)

    await callback.message.edit_text(text, reply_markup=keyboard)


class CopyState(StatesGroup):
    waiting_for_url = State()

@router.callback_query(F.data == "copy_website")
async def copy_website_handler(callback: CallbackQuery, state: FSMContext):
    tg_id = callback.from_user.id
    tokens = await get_tokens(tg_id)

    user = await get_user(tg_id)

    lang = user.language if user and user.language else 'en'


    sub_days = await get_sub(tg_id)

    if tokens == 0 and sub_days == 0:
        text = texts.insufficient_funds_text.get(lang, 'en')


        keyboard = await keyboards.get_insufficient_keyboard(lang)

        await callback.message.answer(text, reply_markup=keyboard)

        return

    else:
        text = texts.send_url_text.get(lang, texts.send_url_text['en'])

        await state.update_data(lang=lang)

        await state.set_state(CopyState.waiting_for_url)

        await callback.message.answer(text)

@router.message(CopyState.waiting_for_url)
async def process_url(message: Message, state: FSMContext, bot: Bot):
    data = await state.get_data()
    lang = data.get('lang', 'en')

    user = await get_user(message.from_user.id)


    url = message.text


    if not url.startswith("http://") and not url.startswith("https://"):
        text = texts.invalid_url.get(lang, texts.invalid_url['en'])

        await message.answer(text)
        return


    await state.clear()
    text_loading = texts.loading_text.get(lang, texts.loading_text['en'])

    load_text = await message.answer(text_loading)

    try:
        # logger.info("[HANDLER] Starting copy flow")
        if user.sub_days <= 0:
            await reduce_tokens(message.from_user.id, 1)

        site_dir = await copy_site(url, message.from_user.id)
        if site_dir == {401 : "auth_required"}:
            text = texts.auth_required_text.get(lang, texts.auth_required_text['en'])
            await message.answer(text)
            await bot.delete_message(chat_id=message.from_user.id, message_id=load_text.message_id)
            await add_tokens(message.from_user.id, 1)
            return
        # logger.info(f"[HANDLER] Copy finished: {site_dir}")

        zip_path = zip_site(site_dir)
        # logger.info(f"[HANDLER] Zip created: {zip_path}")

        if not zip_path.exists():
            logger.error("[HANDLER] ZIP does not exist before sending!")
            await message.answer("ZIP does not exist")
            return

        # logger.info("[HANDLER] Sending zip to Telegram")

        caption = texts.site_copied_text.get(lang, texts.site_copied_text['en'])

        msg = await message.answer_document(
            document=FSInputFile(zip_path),
            caption=caption
        )

        # logger.info("[HANDLER] ZIP sent successfully")

        await add_site(
            tg_id=message.from_user.id,
            url=url,
            date=datetime.utcnow(),
            message_id=msg.message_id,
            status='active'
        )

        # logger.info("[HANDLER] Cleaning up files")

        shutil.rmtree(site_dir, ignore_errors=True)
        zip_path.unlink(missing_ok=True)

        await bot.delete_message(chat_id=message.from_user.id, message_id=load_text.message_id)


    except Exception as e:
        logger.exception("[HANDLER] ERROR OCCURRED")


#ДЛЯ ЛИНУКСА

# @router.message(CopyState.waiting_for_url)
# async def process_url(message: Message, state: FSMContext, bot: Bot):
#     url = message.text.strip()
#     user = await get_user(message.from_user.id)
#     lang = user.language if user and user.language else 'en'
#
#     if not url.startswith(("http://", "https://")):
#         text = texts.invalid_url.get(lang, texts.invalid_url['en'])
#         await message.answer(text)
#         return
#
#     await state.clear()
#     loading_text = texts.loading_text.get(lang, texts.loading_text['en'])
#     status_msg = await message.answer(loading_text)
#
#     try:
#         if user.sub_days <= 0:
#             await reduce_tokens(message.from_user.id, 1)
#
#         site_dir = await copy_site(url, message.from_user.id)
#         zip_path = zip_site(site_dir)
#         caption = texts.site_copied_text.get(lang, texts.site_copied_text['en'])
#         msg = await message.answer_document(
#             document=FSInputFile(zip_path),
#             caption=caption
#         )
#
#         await add_site(tg_id=message.from_user.id, url=url, date=datetime.utcnow(), message_id=msg.message_id, status='active')
#
#
#         # 🧹 очистка
#         shutil.rmtree(site_dir, ignore_errors=True)
#         zip_path.unlink(missing_ok=True)
#
#         await bot.delete_message(chat_id=message.from_user.id, message_id=status_msg.message_id)
#
#     except Exception as e:
#         print("WGET ERROR:", e)
#         await message.answer(texts.copy_error_text.get(lang, texts.copy_error_text['en']))




#ПРОФИЛЬ

@router.callback_query(F.data == "profile")
async def profile_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    tokens = await get_tokens(tg_id)
    sub_days = await get_sub(tg_id)



    text = await texts.get_profile_text(lang, tokens, sub_days, tg_id)

    await callback.message.edit_text(text, reply_markup=await keyboards.get_profile_keyboard(lang))



#Депозит

@router.callback_query(F.data == "deposit_funds")
async def deposit_funds_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    text = texts.deposit_funds_text.get(lang, texts.deposit_funds_text['en'])

    await callback.message.edit_text(text)


@router.callback_query(F.data == "deposit")
async def deposit_funds_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    text = texts.deposit_text.get(lang, texts.deposit_text['en'])

    keyboard = await keyboards.get_deposit_keyboard(lang)

    await callback.message.edit_text(text, reply_markup=keyboard)

@router.callback_query(F.data == "buy_subscribe")
async def buy_subscribe_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id

    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    text = texts.buy_subscribe_text.get(lang, texts.buy_subscribe_text['en'])

    keyboard = await keyboards.get_buy_subscribe_keyboard(lang)

    await callback.message.edit_text(text, reply_markup=keyboard)

@router.callback_query(F.data.split('-')[0] == "buy_subscribe")
async def buy_subscribe_duration_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id
    time = callback.data.split('-')[1]
    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'



    #Если в будущем будет больше одного способа оплаты

    # text = texts.pay_sub_text.get(lang, texts.pay_sub_text['en'])
    #
    # keyboard = await

    amount = prices.get(lang).get(f'{time}_days') if lang in prices and f'{time}_days' in prices[lang] else prices['en'].get(f'{time}_days')

    if int(amount) > 200:
        text = await texts.pay_sub_yoomoney(lang, f'{amount}-RUB')
    else:
        text = await texts.pay_sub_yoomoney(lang, f'{amount}-USD')


    await callback.message.edit_text(text, reply_markup=await keyboards.get_pay_keyboard(lang, int(amount), 'pay_sub'))


@router.callback_query(F.data == "buy_tokens")
async def buy_tokens_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id
    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'



    text = texts.buy_tokens_text.get(lang, texts.buy_tokens_text['en'])

    keyboard = await keyboards.get_buy_tokens_keyboard(lang)

    await callback.message.edit_text(text, reply_markup=keyboard)

class BuyTokensState(StatesGroup):
    waiting_for_amount = State()

@router.callback_query(F.data == "write_tokens")
async def write_tokens_handler(callback: CallbackQuery, state: FSMContext):
    tg_id = callback.from_user.id
    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    text = texts.write_tokens_text.get(lang, texts.write_tokens_text['en'])

    await state.set_state(BuyTokensState.waiting_for_amount)
    await callback.message.edit_text(text)

@router.message(BuyTokensState.waiting_for_amount)
async def process_token_amount(message: Message, state: FSMContext):
    amount_text = message.text
    user = await get_user(message.from_user.id)
    lang = user.language if user and user.language else 'en'

    try:
        if not amount_text.isdigit() or int(amount_text) <= 0:
            user = await get_user(message.from_user.id)
            lang = user.language if user and user.language else 'en'
            text = texts.invalid_token_amount_text.get(lang, texts.invalid_token_amount_text['en'])
            await message.answer(text)
            return


    except ValueError:
        user = await get_user(message.from_user.id)
        lang = user.language if user and user.language else 'en'
        text = texts.invalid_token_amount_text.get(lang, texts.invalid_token_amount_text['en'])
        await message.answer(text)
        return


    amount = int(amount_text)

    price = token_price.get(lang) * amount

    keyboard = await get_pay_keyboard(lang, price, 'pay_tokens')

    amount_text = f'{price}-USD' if price <= 200 else f'{price}-RUB'

    text = await texts.pay_sub_yoomoney(lang, amount_text)
    await state.clear()
    await message.answer(text, reply_markup=keyboard)



@router.callback_query(F.data.split('-')[0] == "pay_tokens")
async def pay_tokens_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id
    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    amount = int(callback.data.split('-')[1])

    price = token_price.get(lang) * amount


    keyboard = await get_pay_keyboard(lang, price, f'pay_tokens-{amount}')

    amount_text = f'{price}-USD' if price <= 200 else f'{price}-RUB'

    text = await texts.pay_sub_yoomoney(lang, amount_text)

    await callback.message.edit_text(text, reply_markup=keyboard)



@router.callback_query(F.data.startswith("confirm_pay"))
async def confirm_payment_handler(callback: CallbackQuery, bot: Bot):
    await callback.message.delete()

    price = callback.data.split('-')[1]

    if '.' in price:
        price = int(float(price))


    payload_type = callback.data.split('-')[2]
    tg_id = callback.from_user.id


    title, description, label = await texts.invoice_text(callback.from_user.id)


    await bot.send_invoice(
        chat_id=tg_id,
        title=title,
        description=description,
        payload=payload_type,
        provider_token=str(YOOTOKEN),
        currency="RUB",
        start_parameter=payload_type,
        prices=[
            LabeledPrice(label=label, amount=int(price) * 100)
        ]
    )

@router.pre_checkout_query()
async def process_the_checkout_query(checkout: PreCheckoutQuery, bot: Bot):
    await bot.answer_pre_checkout_query(checkout.id, ok=True)

@router.message(F.successful_payment)
async def if_success(message: Message):
    payment = message.successful_payment
    tg_id = message.from_user.id
    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    payment_id = payment.provider_payment_charge_id
    payment_currency = payment.currency
    payment_payload = payment.invoice_payload


    if payment.invoice_payload == "pay_sub":

        for key, value in prices.get(lang, {}).items():
            if value == payment.total_amount / 100:
                time = key.split('_')[0]

                await add_sub(tg_id, int(time))
                break

        amount = payment.total_amount / 100

        await add_payment(tg_id, payment_id, payment_payload, payment_currency, amount)

        text = texts.subscribe_activated_text.get(lang, texts.subscribe_activated_text['en'])

        keyboard = await keyboards.get_main_menu_keyboard(lang)

        await message.answer(text, reply_markup=keyboard)

    elif payment.invoice_payload.split('-')[0] == "pay_tokens":
        price = payment.total_amount / 100
        amount = payment.invoice_payload.split('-')[1]

        await add_tokens(tg_id, int(amount))

        await add_payment(tg_id, payment_id, payment_payload.split('-')[0], payment_currency, price)


        text = texts.add_tokens_text.get(lang)

        keyboard = await keyboards.get_main_menu_keyboard(lang)

        await message.answer(text, reply_markup=keyboard)

#SETTINGS

@router.callback_query(F.data == "settings")
async def settings_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id
    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    text = texts.settings_text.get(lang, texts.settings_text['en'])

    keyboard = await keyboards.get_settings_keyboard(lang)

    await callback.message.edit_text(text, reply_markup=keyboard)

@router.callback_query(F.data == "change_lang")
async def change_language_handler(callback: CallbackQuery):
    tg_id = callback.from_user.id
    user = await get_user(tg_id)
    lang = user.language if user and user.language else 'en'

    text = texts.choose_language_text.get(lang, texts.choose_language_text['en'])

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="English", callback_data="lang_en")
            ],
            [
                InlineKeyboardButton(text="Русский", callback_data="lang_ru")
            ],
            [
                InlineKeyboardButton(text="Português", callback_data="lang_pt")
            ],
            [
                InlineKeyboardButton(text="Français", callback_data="lang_fr")
            ],
            [
                InlineKeyboardButton(text="Italiano", callback_data="lang_it")
            ]
        ]
    )



    await callback.message.edit_text(text, reply_markup=keyboard)















