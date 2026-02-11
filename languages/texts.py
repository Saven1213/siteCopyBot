from db.crud.user import get_sub
from handlers.config import prices

main_menu_text = {
    "ru": "🌐 <b>Добро пожаловать в бота для копирования сайтов!</b>\n\n📋 Выберите действие:",
    "en": "🌐 <b>Welcome to the website copying bot!</b>\n\n📋 Please choose an action:",
    "pt": "🌐 <b>Bem-vindo ao bot de cópia de sites!</b>\n\n📋 Por favor, escolha uma ação:",
    "fr": "🌐 <b>Bienvenue sur le bot de copie de sites Web!</b>\n\n📋 Veuillez choisir une action:",
    "it": "🌐 <b>Benvenuto nel bot di copia dei siti web!</b>\n\n📋 Per favore, scegli un'azione:"
}

insufficient_funds_text = {
    "ru": "⚠️ <b>Недостаточно средств!</b>\n\n💰 Для копирования сайта необходимо пополнить баланс.",
    "en": "⚠️ <b>Insufficient funds!</b>\n\n💰 Please deposit funds to copy the website.",
    "pt": "⚠️ <b>Fundos insuficientes!</b>\n\n💰 Por favor, deposite fundos para copiar o site.",
    "fr": "⚠️ <b>Fonds insuffisants!</b>\n\n💰 Veuillez déposer des fonds pour copier le site Web.",
    "it": "⚠️ <b>Fondi insufficienti!</b>\n\n💰 Per favore, deposita fondi per copiare il sito web."
}

deposit_funds_text = {
    "ru": "💰 <b>Пополнение баланса</b>\n\n💳 Выберите способ пополнения:",
    "en": "💰 <b>Deposit Funds</b>\n\n💳 Please choose a payment method:",
    "pt": "💰 <b>Depositar Fundos</b>\n\n💳 Por favor, escolha um método de pagamento:",
    "fr": "💰 <b>Dépôt de fonds</b>\n\n💳 Veuillez choisir un mode de paiement:",
    "it": "💰 <b>Deposita fondi</b>\n\n💳 Si prega di scegliere un metodo di pagamento:"
}

send_url_text = {
    "ru": "🔗 <b>Отправьте URL сайта</b>\n\n📎 Пример: <code>https://example.com</code>\n\n⏱ Копирование может занять некоторое время...",
    "en": "🔗 <b>Send the website URL</b>\n\n📎 Example: <code>https://example.com</code>\n\n⏱ Copying may take some time...",
    "pt": "🔗 <b>Envie a URL do site</b>\n\n📎 Exemplo: <code>https://example.com</code>\n\n⏱ A cópia pode levar algum tempo...",
    "fr": "🔗 <b>Envoyez l'URL du site Web</b>\n\n📎 Exemple: <code>https://example.com</code>\n\n⏱ La copie peut prendre du temps...",
    "it": "🔗 <b>Invia l'URL del sito web</b>\n\n📎 Esempio: <code>https://example.com</code>\n\n⏱ La copia potrebbe richiedere tempo..."
}

invalid_url = {
    'ru': "❌ <b>Неверный формат URL</b>\n\nПожалуйста, отправьте валидный URL в формате:\n<code>http://example.com</code> или <code>https://example.com</code>",
    'en': "❌ <b>Invalid URL format</b>\n\nPlease send a valid URL in the format:\n<code>http://example.com</code> or <code>https://example.com</code>",
    'pt': "❌ <b>Formato de URL inválido</b>\n\nPor favor, envie um URL válido no formato:\n<code>http://example.com</code> ou <code>https://example.com</code>",
    'fr': "❌ <b>Format d'URL invalide</b>\n\nVeuillez envoyer une URL valide au format:\n<code>http://example.com</code> ou <code>https://example.com</code>",
    'it': "❌ <b>Formato URL non valido</b>\n\nSi prega di inviare un URL valido nel formato:\n<code>http://example.com</code> o <code>https://example.com</code>"
}

async def get_profile_text(lang: str, tokens: int, sub_days: int, tg_id: int) -> str:
    sub = await get_sub(tg_id=tg_id)

    texts = {
        f"ru": f"👤 <b>Ваш профиль</b>\n\n💰 Токены: <b>{tokens}</b>\n 📅 {f'Подписка истекает через: <b>{sub_days}</b>' if sub > 0 else 'Нет активной подписки'}",
        f"en": f"👤 <b>Your profile</b>\n\n💰 Tokens: <b>{tokens}</b>\n📅 {f'Subscription expires in: <b>{sub_days}</b>' if sub > 0 else 'No active subscription'}",
        f"pt": f"👤 <b>Seu perfil</b>\n\n💰 Tokens: <b>{tokens}</b>\n📅 {f'Assinatura expira em: <b>{sub_days}</b>' if sub > 0 else 'Sem assinatura ativa'}",
        f"fr": f"👤 <b>Votre profil</b>\n\n💰 Tokens: <b>{tokens}</b>\n📅 {f'abonnement expire dans: <b>{sub_days}</b>' if sub > 0 else 'Aucun abonnement actif'}",
        f"it": f"👤 <b>Il tuo profilo</b>\n\n💰 Tokens: <b>{tokens}</b>\n📅 {f'Abbonamento scade tra: <b>{sub_days}</b>' if sub > 0 else 'Nessun abbonamento attivo'}"
    }

    return texts.get(lang, texts['en'])

deposit_text = {
    "ru": "💰 <b>Пополнение баланса</b>\n\nВыберите способ пополнения:",
    "en": "💰 <b>Deposit funds</b>\n\nChoose a deposit method:",
    "pt": "💰 <b>Depositar fundos</b>\n\nEscolha um método de depósito:",
    "fr": "💰 <b>Dépôt de fonds</b>\n\nChoisissez une méthode de dépôt:",
    "it": "💰 <b>Deposita fondi</b>\n\nScegli un metodo di deposito:"
}

buy_subscribe_text = {
    "ru": f"📋 <b>Выберите тарифный план</b>\n\n🔹 30 дней — <b>{prices.get('ru').get('30_days')} ₽</b>\n🔹 3 месяца — <b>{prices.get('ru').get('3_months')} ₽</b>\n🔹 6 месяцев — <b>{prices.get('ru').get('6_months')} ₽</b>\n🔹 12 месяцев — <b>{prices.get('ru').get('12_months')} ₽</b>",
    "en": f"📋 <b>Choose a subscription plan</b>\n\n🔹 30 days — <b>{prices.get('en').get('30_days')} USD</b>\n🔹 3 months — <b>{prices.get('en').get('3_months')} USD</b>\n🔹 6 months — <b>{prices.get('en').get('6_months')} USD</b>\n🔹 12 months — <b>{prices.get('en').get('12_months')} USD</b>",
    "pt": f"📋 <b>Escolha um plano de assinatura</b>\n\n🔹 30 dias — <b>{prices.get('pt').get('30_days')} USD</b>\n🔹 3 meses — <b>{prices.get('pt').get('3_months')} USD</b>\n🔹 6 meses — <b>{prices.get('pt').get('6_months')} USD</b>\n🔹 12 meses — <b>{prices.get('pt').get('12_months')} USD</b>",
    "fr": f"📋 <b>Choisissez un plan d'abonnement</b>\n\n🔹 30 jours — <b>{prices.get('fr').get('30_days')} USD</b>\n🔹 3 mois — <b>{prices.get('fr').get('3_months')} USD</b>\n🔹 6 mois — <b>{prices.get('fr').get('6_months')} USD</b>\n🔹 12 mois — <b>{prices.get('fr').get('12_months')} USD</b>",
    "it": f"📋 <b>Scegli un piano di abbonamento</b>\n\n🔹 30 giorni — <b>{prices.get('it').get('30_days')} USD</b>\n🔹 3 mesi — <b>{prices.get('it').get('3_months')} USD</b>\n🔹 6 mesi — <b>{prices.get('it').get('6_months')} USD</b>\n🔹 12 mesi — <b>{prices.get('it').get('12_months')} USD</b>"
}

pay_sub_text = {
    "ru": "💳 <b>Выберите способ оплаты</b>",
    "en": "💳 <b>Choose a payment method</b>",
    "pt": "💳 <b>Escolha um método de pagamento</b>",
    "fr": "💳 <b>Choisissez une méthode de paiement</b>",
    "it": "💳 <b>Scegli un metodo di pagamento</b>"
}

async def pay_sub_yoomoney(lang, amount: str):
    price = amount.split('-')[0]
    currency = amount.split('-')[1]

    texts = {
        "ru": f"💳 <b>Оплата подписки</b>\n\n💰 Сумма к оплате: <b>{price} {currency}</b>\n\n🔗 Пожалуйста, перейдите по ссылке ниже для завершения платежа:",
        "en": f"💳 <b>Subscription payment</b>\n\n💰 Amount to pay: <b>{price} {currency}</b>\n\n🔗 Please follow the link below to complete the payment:",
        "pt": f"💳 <b>Pagamento de assinatura</b>\n\n💰 Valor a pagar: <b>{price} {currency}</b>\n\n🔗 Por favor, siga o link abaixo para concluir o pagamento:",
        "fr": f"💳 <b>Paiement d'abonnement</b>\n\n💰 Montant à payer: <b>{price} {currency}</b>\n\n🔗 Veuillez suivre le lien ci-dessous pour effectuer le paiement:",
        "it": f"💳 <b>Pagamento dell'abbonamento</b>\n\n💰 Importo da pagare: <b>{price} {currency}</b>\n\n🔗 Si prega di seguire il link qui sotto per completare il pagamento:"
    }

    return texts.get(lang, texts['en'])

async def invoice_text(lang):
    title = {
        "ru": "📄 Оплата подписки",
        "en": "📄 Subscription payment",
        "pt": "📄 Pagamento de assinatura",
        "fr": "📄 Paiement d'abonnement",
        "it": "📄 Pagamento dell'abbonamento"
    }

    description = {
        "ru": "✅ Оплата подписки на копирование сайтов",
        "en": "✅ Payment for website copying subscription",
        "pt": "✅ Pagamento para assinatura de cópia de sites",
        "fr": "✅ Paiement pour l'abonnement de copie de sites Web",
        "it": "✅ Pagamento per l'abbonamento alla copia dei siti web"
    }

    label = {
        "ru": "💰 К оплате",
        "en": "💰 To pay",
        "pt": "💰 A pagar",
        "fr": "💰 À payer",
        "it": "💰 Da pagare"
    }

    return title.get(lang, title['en']), description.get(lang, description['en']), label.get(lang, label['en'])

buy_tokens_text = {
    "ru": "🪙 <b>Покупка токенов</b>\n\nВыберите количество токенов:",
    "en": "🪙 <b>Buy tokens</b>\n\nChoose the number of tokens:",
    "pt": "🪙 <b>Comprar tokens</b>\n\nEscolha o número de tokens:",
    "fr": "🪙 <b>Acheter des tokens</b>\n\nChoisissez le nombre de tokens:",
    "it": "🪙 <b>Acquista token</b>\n\nScegli il numero di token:"
}

write_tokens_text = {
    "ru": "✏️ <b>Введите количество токенов</b>\n\nНапишите число токенов, которое хотите приобрести:",
    "en": "✏️ <b>Enter the number of tokens</b>\n\nPlease enter the amount of tokens you wish to purchase:",
    "pt": "✏️ <b>Digite o número de tokens</b>\n\nPor favor, insira a quantidade de tokens que deseja comprar:",
    "fr": "✏️ <b>Entrez le nombre de tokens</b>\n\nVeuillez saisir le nombre de tokens que vous souhaitez acheter:",
    "it": "✏️ <b>Inserisci il numero di token</b>\n\nInserisci la quantità di token che desideri acquistare:"
}

invalid_token_amount_text = {
    "ru": "❌ <b>Неверное количество токенов</b>\n\nПожалуйста, введите корректное число (например: 10, 50, 100):",
    "en": "❌ <b>Invalid token amount</b>\n\nPlease enter a valid number (e.g. 10, 50, 100):",
    "pt": "❌ <b>Quantidade de tokens inválida</b>\n\nPor favor, insira um número válido (ex: 10, 50, 100):",
    "fr": "❌ <b>Nombre de tokens invalide</b>\n\nVeuillez entrer un nombre valide (ex: 10, 50, 100):",
    "it": "❌ <b>Importo token non valido</b>\n\nInserisci un numero valido (es: 10, 50, 100):"
}

add_tokens_text = {
    "ru": "✅ <b>Токены успешно добавлены!</b>\n\n💰 Ваш баланс обновлен.",
    "en": "✅ <b>Tokens successfully added!</b>\n\n💰 Your balance has been updated.",
    "pt": "✅ <b>Tokens adicionados com sucesso!</b>\n\n💰 Seu saldo foi atualizado.",
    "fr": "✅ <b>Tokens ajoutés avec succès!</b>\n\n💰 Votre solde a été mis à jour.",
    "it": "✅ <b>Token aggiunti con successo!</b>\n\n💰 Il tuo saldo è stato aggiornato."
}

subscribe_activated_text = {
    "ru": "🎉 <b>Подписка успешно активирована!</b>\n\n✨ Теперь вы можете копировать сайты без ограничений.",
    "en": "🎉 <b>Subscription successfully activated!</b>\n\n✨ Now you can copy websites without restrictions.",
    "pt": "🎉 <b>Assinatura ativada com sucesso!</b>\n\n✨ Agora você pode copiar sites sem restrições.",
    "fr": "🎉 <b>Abonnement activé avec succès!</b>\n\n✨ Maintenant, vous pouvez copier des sites Web sans restrictions.",
    "it": "🎉 <b>Abbonamento attivato con successo!</b>\n\n✨ Ora puoi copiare siti web senza restrizioni."
}

loading_text = {
    "ru": "⏳ <b>Загрузка сайта...</b>\n\n🔄 Это может занять некоторое время\n\n📬 Вы получите уведомление, когда сайт будет готов.",
    'en': "⏳ <b>Loading website...</b>\n\n🔄 This may take a while\n\n📬 You will receive a notification when the website is ready.",
    'pt': "⏳ <b>Carregando site...</b>\n\n🔄 Isso pode levar algum tempo\n\n📬 Você receberá uma notificação quando o site estiver pronto.",
    'fr': "⏳ <b>Chargement du site...</b>\n\n🔄 Cela peut prendre du temps\n\n📬 Vous recevrez une notification lorsque le site sera prêt.",
    'it': "⏳ <b>Caricamento del sito...</b>\n\n🔄 Potrebbe richiedere del tempo\n\n📬 Riceverai una notifica quando il sito sarà pronto."
}

site_copied_text = {
    "ru": "✅ <b>Сайт успешно скопирован!</b>\n\n📦 Нажмите на файл ниже, чтобы скачать архив:",
    "en": "✅ <b>Website successfully copied!</b>\n\n📦 Click the file below to download the archive:",
    "pt": "✅ <b>Site copiado com sucesso!</b>\n\n📦 Clique no arquivo abaixo para baixar o arquivo:",
    "fr": "✅ <b>Site Web copié avec succès!</b>\n\n📦 Cliquez sur le fichier ci-dessous pour télécharger l'archive:",
    "it": "✅ <b>Sito web copiato con successo!</b>\n\n📦 Clicca sul file qui sotto per scaricare l'archivio:"
}

copy_error_text = {
    "ru": "⚠️ <b>Ошибка при копировании сайта</b>\n\n❌ Что-то пошло не так\n\n🔄 Пожалуйста, попробуйте снова позже.",
    "en": "⚠️ <b>Error copying website</b>\n\n❌ Something went wrong\n\n🔄 Please try again later.",
    "pt": "⚠️ <b>Erro ao copiar o site</b>\n\n❌ Algo deu errado\n\n🔄 Por favor, tente novamente mais tarde.",
    "fr": "⚠️ <b>Erreur lors de la copie du site</b>\n\n❌ Quelque chose s'est mal passé\n\n🔄 Veuillez réessayer plus tard.",
    "it": "⚠️ <b>Errore durante la copia del sito</b>\n\n❌ Qualcosa è andato storto\n\n🔄 Per favore, riprova più tardi."
}

auth_required_text = {
    "ru": "🔒 <b>Сайт требует авторизацию</b>\n\n⚠️ Убедитесь, что сайт доступен без логина и пароля\n\n🔄 Попробуйте другой URL или проверьте доступность сайта.",
    "en": "🔒 <b>Website requires authentication</b>\n\n⚠️ Make sure the site is accessible without login and password\n\n🔄 Try another URL or check the site availability.",
    "pt": "🔒 <b>O site requer autenticação</b>\n\n⚠️ Certifique-se de que o site está acessível sem login e senha\n\n🔄 Tente outro URL ou verifique a disponibilidade do site.",
    "fr": "🔒 <b>Le site nécessite une authentification</b>\n\n⚠️ Assurez-vous que le site est accessible sans identifiant et mot de passe\n\n🔄 Essayez une autre URL ou vérifiez la disponibilité du site.",
    "it": "🔒 <b>Il sito richiede l'autenticazione</b>\n\n⚠️ Assicurati che il sito sia accessibile senza login e password\n\n🔄 Prova un altro URL o verifica la disponibilità del sito."
}

settings_text = {
    "ru": "⚙️ <b>Настройки</b>\n\n📌 Выберите действие:",
    "en": "⚙️ <b>Settings</b>\n\n📌 Choose an action:",
    "pt": "⚙️ <b>Configurações</b>\n\n📌 Escolha uma ação:",
    "fr": "⚙️ <b>Paramètres</b>\n\n📌 Choisissez une action:",
    "it": "⚙️ <b>Impostazioni</b>\n\n📌 Scegli un'azione:"
}

choose_language_text = {
    "ru": "🌐 <b>Выберите язык</b>\n\nПожалуйста, выберите предпочитаемый язык интерфейса:",
    "en": "🌐 <b>Choose a language</b>\n\nPlease select your preferred interface language:",
    "pt": "🌐 <b>Escolha um idioma</b>\n\nPor favor, selecione seu idioma de interface preferido:",
    "fr": "🌐 <b>Choisissez une langue</b>\n\nVeuillez sélectionner votre langue d'interface préférée:",
    "it": "🌐 <b>Scegli una lingua</b>\n\nSeleziona la tua lingua preferita per l'interfaccia:"
}
