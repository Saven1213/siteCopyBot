from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


async def get_main_menu_keyboard(lang) -> InlineKeyboardMarkup:
    """
    Возвращает основное меню в виде InlineKeyboardMarkup.
    """
    # в словарь добавь кнопку копировать сайт настройки профиль
    languages = {
        "ru": {
            'copy_website': 'Копировать сайт',
            'settings': 'Настройки',
            'profile': 'Профиль'
        },
        "en": {
            'copy_website': 'Copy website',
            'settings': 'Settings',
            'profile': 'Profile'
        },
        "pt": {
            'copy_website': 'Copiar site',
            'settings': 'Configurações',
            'profile': 'Perfil'
        },
        "fr": {
            'copy_website': 'Copier le site Web',
            'settings': 'Paramètres',
            'profile': 'Profil'
        },
        "it": {
            'copy_website': 'Copia sito web',
            'settings': 'Impostazioni',
            'profile': 'Profilo'
        },
    }


    texts = languages.get(lang, languages['en'])


    main_menu_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=texts.get('copy_website'), callback_data="copy_website")
            ],
            [
                InlineKeyboardButton(text=texts.get('profile'), callback_data="profile")
            ],
            [
                InlineKeyboardButton(text=texts.get('settings'), callback_data="settings")
            ]
        ]
    )

    return main_menu_keyboard

async def get_insufficient_keyboard(lang) -> InlineKeyboardMarkup:
    """
    Возвращает клавиатуру для недостатка средств.
    """

    languages = {
        "ru": {'deposit': 'Пополнить баланс'},
        "en": {'deposit': 'Deposit funds'},
        "pt": {'deposit': 'Depositar fundos'},
        "fr": {'deposit': 'Déposer des fonds'},
        "it": {'deposit': 'Deposita fondi'},
    }



    texts = languages.get(lang, languages['en'])


    insufficient_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=texts.get('deposit'), callback_data="deposit")
            ]
        ]
    )

    return insufficient_keyboard

async def get_profile_keyboard(lang) -> InlineKeyboardMarkup:
    """
    Возвращает клавиатуру для профиля.
    """

    languages = {
        "ru": {'back': 'Назад', 'deposit': 'Пополнить баланс'},
        "en": {'back': 'Back', 'deposit': 'Deposit funds'},
        "pt": {'back': 'Voltar', 'deposit': 'Depositar fundos'},
        "fr": {'back': 'Retour', 'deposit': 'Déposer des fonds'},
        "it": {'back': 'Indietro', 'deposit': 'Deposita fondi'},
    }

    texts = languages.get(lang, languages['en'])

    profile_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text=texts.get('deposit'), callback_data="deposit")
            ],
            [
                InlineKeyboardButton(text=texts.get('back'), callback_data="main_menu")
            ]
        ]
    )

    return profile_keyboard


