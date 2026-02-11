from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup



async def get_main_menu_keyboard(lang) -> InlineKeyboardMarkup:
    languages = {
        "ru": {
            'copy_website': '📋 Копировать сайт',
            'settings': '⚙️ Настройки',
            'profile': '👤 Профиль'
        },
        "en": {
            'copy_website': '📋 Copy website',
            'settings': '⚙️ Settings',
            'profile': '👤 Profile'
        },
        "pt": {
            'copy_website': '📋 Copiar site',
            'settings': '⚙️ Configurações',
            'profile': '👤 Perfil'
        },
        "fr": {
            'copy_website': '📋 Copier le site',
            'settings': '⚙️ Paramètres',
            'profile': '👤 Profil'
        },
        "it": {
            'copy_website': '📋 Copia sito',
            'settings': '⚙️ Impostazioni',
            'profile': '👤 Profilo'
        },
    }

    texts = languages.get(lang, languages['en'])

    main_menu_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('copy_website'), callback_data="copy_website")],
            [InlineKeyboardButton(text=texts.get('profile'), callback_data="profile")],
            [InlineKeyboardButton(text=texts.get('settings'), callback_data="settings")]
        ]
    )
    return main_menu_keyboard

async def get_insufficient_keyboard(lang) -> InlineKeyboardMarkup:
    languages = {
        "ru": {'deposit': '💰 Пополнить баланс'},
        "en": {'deposit': '💰 Deposit funds'},
        "pt": {'deposit': '💰 Depositar fundos'},
        "fr": {'deposit': '💰 Déposer des fonds'},
        "it": {'deposit': '💰 Deposita fondi'},
    }

    texts = languages.get(lang, languages['en'])

    insufficient_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('deposit'), callback_data="deposit")]
        ]
    )
    return insufficient_keyboard

async def get_profile_keyboard(lang) -> InlineKeyboardMarkup:
    languages = {
        "ru": {'back': '◀️ Назад', 'deposit': '💰 Пополнить баланс'},
        "en": {'back': '◀️ Back', 'deposit': '💰 Deposit funds'},
        "pt": {'back': '◀️ Voltar', 'deposit': '💰 Depositar fundos'},
        "fr": {'back': '◀️ Retour', 'deposit': '💰 Déposer des fonds'},
        "it": {'back': '◀️ Indietro', 'deposit': '💰 Deposita fondi'},
    }

    texts = languages.get(lang, languages['en'])

    profile_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('deposit'), callback_data="deposit")],
            [InlineKeyboardButton(text=texts.get('back'), callback_data="main")]
        ]
    )
    return profile_keyboard

async def get_deposit_keyboard(lang):
    languages = {
        "ru": {
            'sub': '📅 Подписка - 990 ₽/мес',
            'token': '🪙 Купить токены',
            'back': '◀️ Назад'
        },
        "en": {
            'sub': '📅 Subscription - 12 USD/mo',
            'token': '🪙 Buy tokens',
            'back': '◀️ Back'
        },
        "pt": {
            'sub': '📅 Assinatura - 12 USD/mês',
            'token': '🪙 Comprar tokens',
            'back': '◀️ Voltar'
        },
        "fr": {
            'sub': '📅 Abonnement - 12 USD/mois',
            'token': '🪙 Acheter des tokens',
            'back': '◀️ Retour'
        },
        "it": {
            'sub': '📅 Abbonamento - 12 USD/mese',
            'token': '🪙 Acquista token',
            'back': '◀️ Indietro'
        },
    }

    texts = languages.get(lang, languages['en'])

    deposit_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('sub'), callback_data="buy_subscribe")],
            [InlineKeyboardButton(text=texts.get('token'), callback_data="buy_tokens")],
            [InlineKeyboardButton(text=texts.get('back'), callback_data="main")]
        ]
    )
    return deposit_keyboard

async def get_buy_subscribe_keyboard(lang) -> InlineKeyboardMarkup:
    languages = {
        "ru": {'30': '30 дней', '90': '3 месяца', '180': '6 месяцев', '365': '12 месяцев', 'back': '◀️ Назад'},
        "en": {'30': '30 days', '90': '3 months', '180': '6 months', '365': '12 months', 'back': '◀️ Back'},
        "pt": {'30': '30 dias', '90': '3 meses', '180': '6 meses', '365': '12 meses', 'back': '◀️ Voltar'},
        "fr": {'30': '30 jours', '90': '3 mois', '180': '6 mois', '365': '12 mois', 'back': '◀️ Retour'},
        "it": {'30': '30 giorni', '90': '3 mesi', '180': '6 mesi', '365': '12 mesi', 'back': '◀️ Indietro'},
    }

    texts = languages.get(lang, languages['en'])

    subscribe_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('30'), callback_data="buy_subscribe-30")],
            [InlineKeyboardButton(text=texts.get('90'), callback_data="buy_subscribe-90")],
            [InlineKeyboardButton(text=texts.get('180'), callback_data="buy_subscribe-180")],
            [InlineKeyboardButton(text=texts.get('365'), callback_data="buy_subscribe-365")],
            [InlineKeyboardButton(text=texts.get('back'), callback_data="deposit")]
        ]
    )
    return subscribe_keyboard

async def choose_pay(lang) -> InlineKeyboardMarkup:
    languages = {
        "ru": {'qiwi': '🥝 Qiwi', 'yoomoney': '💰 YooMoney', 'back': '◀️ Назад'},
        "en": {'qiwi': '🥝 Qiwi', 'yoomoney': '💰 YooMoney', 'back': '◀️ Back'},
        "pt": {'qiwi': '🥝 Qiwi', 'yoomoney': '💰 YooMoney', 'back': '◀️ Voltar'},
        "fr": {'qiwi': '🥝 Qiwi', 'yoomoney': '💰 YooMoney', 'back': '◀️ Retour'},
        "it": {'qiwi': '🥝 Qiwi', 'yoomoney': '💰 YooMoney', 'back': '◀️ Indietro'},
    }

    texts = languages.get(lang, languages['en'])

    pay_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('qiwi'), callback_data="pay_qiwi")],
            [InlineKeyboardButton(text=texts.get('yoomoney'), callback_data="pay_yoomoney")],
            [InlineKeyboardButton(text=texts.get('back'), callback_data="deposit")]
        ]
    )
    return pay_keyboard

async def get_pay_keyboard(lang, amount, payload_type) -> InlineKeyboardMarkup:
    languages = {
        "ru": {'pay': '✅ Оплатить', 'back': '◀️ Назад'},
        "en": {'pay': '✅ Pay', 'back': '◀️ Back'},
        "pt": {'pay': '✅ Pagar', 'back': '◀️ Voltar'},
        "fr": {'pay': '✅ Payer', 'back': '◀️ Retour'},
        "it": {'pay': '✅ Paga', 'back': '◀️ Indietro'},
    }

    texts = languages.get(lang, languages['en'])

    pay_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('pay'), callback_data=f"confirm_pay-{amount}-{payload_type}")],
            [InlineKeyboardButton(text=texts.get('back'), callback_data="choose_pay")]
        ]
    )
    return pay_keyboard

async def get_buy_tokens_keyboard(lang) -> InlineKeyboardMarkup:
    languages = {
        "ru": {'buy_1': '🪙 Купить 1 токен', 'buy_3': '🪙 Купить 3 токена', 'write': '✏️ Ввести самостоятельно', 'back': '◀️ Назад'},
        "en": {'buy_1': '🪙 Buy 1 token', 'buy_3': '🪙 Buy 3 tokens', 'write': '✏️ Enter manually', 'back': '◀️ Back'},
        "pt": {'buy_1': '🪙 Comprar 1 token', 'buy_3': '🪙 Comprar 3 tokens', 'write': '✏️ Digitar manualmente', 'back': '◀️ Voltar'},
        "fr": {'buy_1': '🪙 Acheter 1 token', 'buy_3': '🪙 Acheter 3 tokens', 'write': '✏️ Saisir manuellement', 'back': '◀️ Retour'},
        "it": {'buy_1': '🪙 Acquista 1 token', 'buy_3': '🪙 Acquista 3 token', 'write': '✏️ Inserisci manualmente', 'back': '◀️ Indietro'},
    }

    texts = languages.get(lang, languages['en'])

    buy_tokens_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('buy_1'), callback_data="pay_tokens-1")],
            [InlineKeyboardButton(text=texts.get('buy_3'), callback_data="pay_tokens-3")],
            [InlineKeyboardButton(text=texts.get('write'), callback_data="write_tokens")],
            [InlineKeyboardButton(text=texts.get('back'), callback_data="deposit")]
        ]
    )
    return buy_tokens_keyboard

async def get_settings_keyboard(lang) -> InlineKeyboardMarkup:
    languages = {
        "ru": {'change_lang': '🌐 Сменить язык', 'back': '◀️ Назад'},
        "en": {'change_lang': '🌐 Change language', 'back': '◀️ Back'},
        "pt": {'change_lang': '🌐 Mudar idioma', 'back': '◀️ Voltar'},
        "fr": {'change_lang': '🌐 Changer de langue', 'back': '◀️ Retour'},
        "it": {'change_lang': '🌐 Cambiare lingua', 'back': '◀️ Indietro'},
    }

    texts = languages.get(lang, languages['en'])

    settings_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=texts.get('change_lang'), callback_data="change_lang")],
            [InlineKeyboardButton(text=texts.get('back'), callback_data="main")]
        ]
    )
    return settings_keyboard