main_menu_text = {
    "ru": "Добро пожаловать в бота для копирования сайтов! Выберите действие:",
    "en": "Welcome to the website copying bot! Please choose an action:",
    "pt": "Bem-vindo ao bot de cópia de sites! Por favor, escolha uma ação:",
    "fr": "Bienvenue sur le bot de copie de sites Web! Veuillez choisir une action:",
    "it": "Benvenuto nel bot di copia dei siti web! Per favore, scegli un'azione:"
}


insufficient_funds_text = {
    "ru": "Недостаточно средств для копирования сайта. Пожалуйста, пополните баланс.",
    "en": "Insufficient funds to copy the website. Please deposit funds.",
    "pt": "Fundos insuficientes para copiar o site. Por favor, deposite fundos.",
    "fr": "Fonds insuffisants pour copier le site Web. Veuillez déposer des fonds.",
    "it": "Fondi insufficienti per copiare il sito web. Per favore, deposita fondi."
}


deposit_funds_text = {
    "ru": "Пожалуйста, выберите способ пополнения баланса:",
    "en": "Please choose a method to deposit funds:",
    "pt": "Por favor, escolha um método para depositar fundos:",
    "fr": "Veuillez choisir une méthode pour déposer des fonds:",
    "it": "Si prega di scegliere un metodo per depositare fondi:"
}

send_url_text = {
    "ru": "Пожалуйста, отправьте URL сайта, который вы хотите скопировать.",
    "en": "Please send the URL of the website you want to copy.",
    "pt": "Por favor, envie a URL do site que você deseja copiar.",
    "fr": "Veuillez envoyer l'URL du site Web que vous souhaitez copier.",
    "it": "Si prega di inviare l'URL del sito web che si desidera copiare."
}

invalid_url = {
    'ru': "Пожалуйста отправьте валидный url в формате http:// или https://",
    'en': "Please send a valid URL in the format http:// or https://",
    'pt': "Por favor, envie um URL válido no formato http:// ou https://",
    'fr': "Veuillez envoyer une URL valide au format http:// ou https://",
    'it': "Si prega di inviare un URL valido nel formato http:// o https://"
}

async def get_profile_text(lang: str, tokens: int, sub_days: int) -> str:
    texts = {
        "ru": f"Ваш профиль:\n\nТокены: {tokens}\nДней подписки: {sub_days}",
        "en": f"Your profile:\n\nTokens: {tokens}\nSubscription days: {sub_days}",
        "pt": f"Seu perfil:\n\nTokens: {tokens}\nDias de assinatura: {sub_days}",
        "fr": f"Votre profil:\n\nTokens: {tokens}\nJours d'abonnement: {sub_days}",
        "it": f"Il tuo profilo:\n\nToken: {tokens}\nGiorni di abbonamento: {sub_days}"
    }

    return texts.get(lang, texts['en'])

async