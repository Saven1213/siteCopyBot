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

deposit_text = {
    "ru": "Выберите способ пополнения баланса:",
    "en": "Choose a method to deposit funds:",
    "pt": "Escolha um método para depositar fundos:",
    "fr": "Choisissez une méthode pour déposer des fonds:",
    "it": "Scegli un metodo per depositare fondi:"
}

from handlers.config import prices



buy_subscribe_text = {
    "ru": f"Выберите тарифный план подписки:\n\n30 дней - {prices.get('ru').get('30_days')} рублей\n3 месяца - {prices.get('ru').get('3_months')} рублей\n6 месяцев - {prices.get('ru').get('6_months')} рублей\n12 месяцев - {prices.get('ru').get('12_months')} рублей",
    "en": f"Choose a subscription plan:\n\n30 days - {prices.get('en').get('30_days')} USD\n3 months - {prices.get('en').get('3_months')} USD\n6 months - {prices.get('en').get('6_months')} USD\n12 months - {prices.get('en').get('12_months')} USD",
    "pt": f"Escolha um plano de assinatura:\n\n30 dias - {prices.get('pt').get('30_days')} USD\n3 meses - {prices.get('pt').get('3_months')} USD\n6 meses - {prices.get('pt').get('6_months')} USD\n12 meses - {prices.get('pt').get('12_months')} USD",
    "fr": f"Choisissez un plan d'abonnement:\n\n30 jours - {prices.get('fr').get('30_days')} USD\n3 mois - {prices.get('fr').get('3_months')} USD\n6 mois - {prices.get('fr').get('6_months')} USD\n12 mois - {prices.get('fr').get('   12_months')} USD",
    "it": f"Scegli un piano di abbonamento:\n\n30 giorni - {prices.get('it').get('30_days')} USD\n3 mesi - {prices.get('it').get('3_months')} USD\n6 mesi - {prices.get('it'). get('6_months')} USD\n12 mesi - {prices.get('it').get('12_months')} USD",
}

pay_sub_text = {
    "ru": "Выберите способ оплаты:",
    "en": "Choose a payment method:",
    "pt": "Escolha um método de pagamento:",
    "fr": "Choisissez une méthode de paiement:",
    "it": "Scegli un metodo di pagamento:"
}

async def pay_sub_yoomoney(lang, amount: str):
    price = amount.split('-')[0]
    currency = amount.split('-')[1]

    texts = {
        "ru": f"Оплатите сумму в размере {price} {currency}\n\nПожалуйста, перейдите по ссылке для оплаты.",
        "en": f"Please pay the amount of {price} {currency}\n\nPlease follow the link to make the payment.",
        "pt": f"Por favor, pague o valor de {price} {currency}\n\nPor favor, siga o link para fazer o pagamento.",
        "fr": f"Veuillez payer le montant de {price} {currency}\n\nVeuillez suivre le lien pour effectuer le paiement.",
        "it": f"Si prega di pagare l'importo di {price} {currency}\n\nSi prega di seguire il link per effettuare il pagamento."
    }




    return texts.get(lang, texts['en'])

async def invoice_text(lang):
    title = {
        "ru": "Оплата подписки",
        "en": "Subscription payment",
        "pt": "Pagamento de assinatura",
        "fr": "Paiement d'abonnement",
        "it": "Pagamento dell'abbonamento"
    }

    description = {
        "ru": "Оплата подписки на копирование сайтов",
        "en": "Payment for website copying subscription",
        "pt": "Pagamento para assinatura de cópia de sites",
        "fr": "Paiement pour l'abonnement de copie de sites Web",
        "it": "Pagamento per l'abbonamento alla copia dei siti web"
    }

    label = {
        "ru": "К оплате",
        "en": "To pay",
        "pt": "A pagar",
        "fr": "À payer",
        "it": "Da pagare"
    }

    return title.get(lang, title['en']), description.get(lang, description['en']), label.get(lang, label['en'])

buy_tokens_text = {
    "ru": "Выберите количество токенов для покупки:",
    "en": "Choose the number of tokens to buy:",
    "pt": "Escolha o número de tokens para comprar:",
    "fr": "Choisissez le nombre de tokens à acheter:",
    "it": "Scegli il numero di token da acquistare:"
}

write_tokens_text = {
    "ru": "Пожалуйста, введите количество токенов для покупки:",
    "en": "Please enter the number of tokens to buy:",
    "pt": "Por favor, insira o número de tokens para comprar:",
    "fr": "Veuillez entrer le nombre de tokens à acheter:",
    "it": "Si prega di inserire il numero di token da acquistare:"
}

invalid_token_amount_text = {
    "ru": "Пожалуйста, введите валидное количество токенов.",
    "en": "Please enter a valid number of tokens.",
    "pt": "Por favor, insira um número válido de tokens.",
    "fr": "Veuillez entrer un nombre valide de tokens.",
    "it": "Si prega di inserire un numero valido di token."
}

add_tokens_text = {
    "ru": "Токены успешно добавлены на ваш баланс!",
    "en": "Tokens have been successfully added to your balance!",
    "pt": "Os tokens foram adicionados com sucesso ao seu saldo!",
    "fr": "Les tokens ont été ajoutés avec succès à votre solde!",
    "it": "I token sono stati aggiunti con successo al tuo saldo!"
}


subscribe_activated_text = {
    "ru": "Подписка успешно активирована! Теперь вы можете копировать сайты без ограничений.",
    "en": "Subscription successfully activated! Now you can copy websites without restrictions.",
    "pt": "Assinatura ativada com sucesso! Agora você pode copiar sites sem restrições.",
    "fr": "Abonnement activé avec succès! Maintenant, vous pouvez copier des sites Web sans restrictions.",
    "it": "Abbonamento attivato con successo! Ora puoi copiare siti web senza restrizioni."
}

loading_text = {
    "ru": "Загрузка сайта, это займет время, пожалуйста подождите\n\nВы получите уведомление, когда сайт будет готов.",
    'en': "Loading the website, this will take some time, please wait\n\nYou will receive a notification when the website is ready.",
    'pt': "Carregando o site, isso levará algum tempo, por favor aguarde\n\nVocê receberá uma notificação quando o site estiver pronto.",
    'fr': "Chargement du site, cela prendra un certain temps, veuillez patienter\n\nVous recevrez une notification lorsque le site sera prêt.",
    'it': "Caricamento del sito, questo richiederà del tempo, per favore attendi\n\nRiceverai una notifica quando il sito sarà pronto."
}

site_copied_text = {
    "ru": "Сайт успешно скопирован! Вы можете скачать его!",
    "en": "The website has been successfully copied! You can download it!",
    "pt": "O site foi copiado com sucesso! Você pode baixá-lo!",
    "fr": "Le site Web a été copié avec succès! Vous pouvez le télécharger!",
    "it": "Il sito web è stato copiato con successo! Puoi scaricarlo!"
}

copy_error_text = {
    "ru": "Произошла ошибка при копировании сайта. Пожалуйста, попробуйте снова позже.",
    "en": "An error occurred while copying the website. Please try again later.",
    "pt": "Ocorreu um erro ao copiar o site. Por favor, tente novamente mais tarde.",
    "fr": "Une erreur s'est produite lors de la copie du site Web. Veuillez réessayer plus tard.",
    "it": "Si è verificato un errore durante la copia del sito web. Per favore, riprova più tardi."
}