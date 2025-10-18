from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup

from src.texts import (
    MESSAGES,
    Language,
    GiftCategory,
    GiftType,
    PriceBracket,
    CATEGORIES,
    GIFT_TYPES,
    BUDGET_OPTIONS
)

def get_language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇰🇿 Қазақ тілі", callback_data="lang_kz"),
            InlineKeyboardButton(text="🇷🇺 Русский язык", callback_data="lang_ru")
        ]
    ])

def get_start_keyboard(language: str) -> InlineKeyboardMarkup:
    text = "Создать анкету" if language == 'ru' else "Сауалнама жасау"
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=text, callback_data="create_survey")],
    ])

def get_categories_keyboard(language: str) -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text=text, callback_data=f"category_{code}")]
        for code, text in CATEGORIES[language]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_gift_types_keyboard(language: str) -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text=text, callback_data=f"gift_type_{code}")]
        for code, text in GIFT_TYPES[language]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_budget_keyboard(language: str) -> InlineKeyboardMarkup:
    buttons = [
        [InlineKeyboardButton(text=text, callback_data=f"budget_{code}")]
        for code, text in BUDGET_OPTIONS[language]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def get_survey_menu(language: str) -> InlineKeyboardMarkup:
    if language == 'ru':
        ai_text = "Попросить AI придумать подарок"
        copy_text = "Скопировать идеи"
    else:
        ai_text = "AI-дан сыйлық ұсыныстарын сұрау"
        copy_text = "Идеяларды көшіру"
    
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=ai_text, callback_data="ai_suggestion")],
        [InlineKeyboardButton(text=copy_text, callback_data="copy_ideas")],
    ])