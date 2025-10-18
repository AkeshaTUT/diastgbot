from enum import Enum

class Language(str, Enum):
    KZ = 'kz'
    RU = 'ru'

class GiftCategory(str, Enum):
    FASHION = 'fashion'
    TECH = 'tech'
    SPORT = 'sport'
    ART = 'art'
    HOME = 'home'
    BOOKS = 'books'
    FLOWERS = 'flowers'
    FOOD = 'food'

class GiftType(str, Enum):
    PRACTICAL = 'practical'
    SYMBOLIC = 'symbolic'
    SPECIAL = 'special'

class PriceBracket(str, Enum):
    LOW = '3k'
    MEDIUM = '10k'
    HIGH = '25k'
    PREMIUM = '25k_plus'

MESSAGES = {
    'welcome': {
        None: "Сәлем! / Привет!\nТаңдаңыз тілді / Выберите язык:",
        'ru': "Привет! Я помогу придумать подарок. Давайте начнем опрос!",
        'kz': "Сәлем! Мен сыйлық таңдауға көмектесемін. Сауалнаманы бастайық!"
    },
    'name': {
        'ru': "Как вас зовут? (Чтобы подарок был персональным.)",
        'kz': "Атыңыз кім? (Сыйлық жеке болу үшін.)"
    },
    'holiday': {
        'ru': "У вас скоро праздник? Если да, то какой (день рождения, юбилей, другое)?",
        'kz': "Жақында мейрамыңыз бар ма? Қайсы (туған күн, мерейтой, басқа)?"
    },
    'age': {
        'ru': "В каком вы возрасте? (чтобы подобрать уместные варианты)",
        'kz': "Жасыңыз қаншада?"
    },
    'interests': {
        'ru': "Что вам больше всего нравится?",
        'kz': "Сізге не ұнайды?"
    },
    'hobby': {
        'ru': "Есть ли хобби, которым вы увлекаетесь? (Например: рисование, футбол, кофе и т.д.)",
        'kz': "Сіздің хоббиіңіз бар ма? (Мысалы: сурет салу, футбол, кофе т.б.)"
    },
    'gift_preferences': {
        'ru': "Какие подарки вам нравятся больше всего?",
        'kz': "Қандай сыйлықтар сізге көбірек ұнайды?"
    },
    'wishlist': {
        'ru': "Есть ли что-то, что вы давно хотели купить, но пока не купили?",
        'kz': "Ұзақ уақыттан бері алғыңыз келіп жүрген, бірақ алмаған нәрсе бар ма?"
    },
    'dislikes': {
        'ru': "Есть ли категории, которые вам не нравятся (например, косметика, одежда и т.д.)?",
        'kz': "Сізге ұнамайтын сыйлық түрлері бар ма? (мысалы, косметика, киім т.б.)"
    },
    'budget': {
        'ru': "На какой бюджет вы хотели бы получать идеи подарков?",
        'kz': "Қай баға ауқымындағы сыйлықтар сізге ыңғайлы?"
    },
    'links': {
        'ru': "Если хотите, добавьте ссылку на конкретные вещи, которые вы присматриваете 👇",
        'kz': "Қаласаңыз, өзіңіз ұнатқан заттың сілтемесін осында қалдырыңыз 👇"
    },
    'thank_you': {
        'ru': "Спасибо! Giftly передаст эти ответы вашему анонимному дарителю 🎁\nОн теперь точно знает, что вам подарить ❤️",
        'kz': "Рақмет! Giftly сіздің жауаптарыңызды анонимді түрде сыйлық берушіге жібереді 🎁\nЕнді ол сізге не сыйлайтынын нақты біледі ❤️"
    }
}

CATEGORIES = {
    'ru': [
        ('fashion', '🧢 Мода / стиль'),
        ('tech', '🎮 Технологии / гаджеты'),
        ('sport', '🏋️‍♂️ Спорт / активный отдых'),
        ('art', '🎨 Искусство / творчество'),
        ('home', '🏡 Дом / уют'),
        ('books', '📚 Книги / образование'),
        ('flowers', '💐 Цветы / романтика'),
        ('food', '🍰 Еда / сладости')
    ],
    'kz': [
        ('fashion', '🧢 Мода / стиль'),
        ('tech', '🎮 Технология / гаджеттер'),
        ('sport', '🏋️‍♂️ Спорт / белсенді өмір'),
        ('art', '🎨 Өнер / шығармашылық'),
        ('home', '🏡 Үй / жайлылық'),
        ('books', '📚 Кітаптар / білім'),
        ('flowers', '💐 Гүлдер / романтика'),
        ('food', '🍰 Тағам / тәттілер')
    ]
}

GIFT_TYPES = {
    'ru': [
        ('practical', '🎁 Практичные (то, что можно использовать каждый день)'),
        ('symbolic', '💖 Символичные (со смыслом, внимание важнее цены)'),
        ('special', '💎 Особенные (необычные вещи, эмоции)')
    ],
    'kz': [
        ('practical', '🎁 Пайдалы (күнделікті қолдануға болатын)'),
        ('symbolic', '💖 Мәнді (бағасы емес, көңіл маңызды)'),
        ('special', '💎 Ерекше (қызық, эмоция сыйлайтын)')
    ]
}

BUDGET_OPTIONS = {
    'ru': [
        ('3k', '💸 до 3 000 ₸'),
        ('10k', '💵 3 000–10 000 ₸'),
        ('25k', '💰 10 000–25 000 ₸'),
        ('25k_plus', '💎 25 000 ₸+')
    ],
    'kz': [
        ('3k', '💸 3 000 ₸ дейін'),
        ('10k', '💵 3 000–10 000 ₸'),
        ('25k', '💰 10 000–25 000 ₸'),
        ('25k_plus', '💎 25 000 ₸+')
    ]
}

def format_survey_results(results: dict, language: str = 'ru') -> str:
    """Format survey results as text"""
    if not results:
        return "Ответы на опрос не найдены" if language == 'ru' else "Сауалнама жауаптары табылмады"
    
    # Получаем текстовые значения для кодов
    interests_text = [
        next((text for code, text in CATEGORIES[language] if code == interest), interest)
        for interest in results['interests']
    ]
    
    gift_preferences_text = [
        next((text for code, text in GIFT_TYPES[language] if code == pref), pref)
        for pref in results['gift_preferences']
    ]
    
    budget_text = next(
        (text for code, text in BUDGET_OPTIONS[language] if code == results['budget']),
        results['budget']
    )
    
    if language == 'ru':
        return f"""🎁 Результаты опроса:

👤 Имя: {results['name']}
🎉 Праздник: {results['holiday']}
👥 Возраст: {results['age']}
❤️ Интересы: 
{chr(10).join('- ' + interest for interest in interests_text)}
🎯 Хобби: {results['hobby']}
🎀 Предпочтения в подарках:
{chr(10).join('- ' + pref for pref in gift_preferences_text)}
📝 Вишлист: {results['wishlist']}
⛔️ Не нравится: {results['dislikes']}
💰 Бюджет: {budget_text}
🔗 Ссылки: {results['links']}"""
    else:
        return f"""🎁 Сауалнама нәтижелері:

👤 Аты: {results['name']}
🎉 Мереке: {results['holiday']}
👥 Жасы: {results['age']}
❤️ Қызығушылықтары: 
{chr(10).join('- ' + interest for interest in interests_text)}
🎯 Хобби: {results['hobby']}
🎀 Сыйлық қалауы:
{chr(10).join('- ' + pref for pref in gift_preferences_text)}
📝 Тілек тізімі: {results['wishlist']}
⛔️ Ұнамайтыны: {results['dislikes']}
💰 Бюджет: {budget_text}
🔗 Сілтемелер: {results['links']}"""