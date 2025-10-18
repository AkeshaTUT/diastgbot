from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from src.keyboards.keyboards import get_start_keyboard, get_language_keyboard
from src.services.survey_service import create_survey, get_survey_results
from src.texts import MESSAGES, Language, format_survey_results
from src.handlers.survey import SurveyStates

router = Router()

@router.message(Command("results"))
async def cmd_results(message: Message, state: FSMContext):
    """Handle /results command"""
    # Get user's language
    user_data = await state.get_data()
    language = user_data.get('language', 'ru')
    
    survey_code = message.text.split()[1] if len(message.text.split()) > 1 else None
    if not survey_code:
        await message.answer(
            "Пожалуйста, укажите код опроса: /results КОД" if language == 'ru'
            else "Сауалнама кодын көрсетіңіз: /results КОД"
        )
        return
    
    # Get survey results
    results = await get_survey_results(survey_code)
    if not results:
        await message.answer(
            "Опрос не найден" if language == 'ru'
            else "Сауалнама табылмады"
        )
        return
    
    # Format and send results
    formatted_results = format_survey_results(results, language)
    await message.answer(formatted_results)

@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    """Handle /start command"""
    # If this is a survey start with code
    if len(message.text.split()) > 1:
        survey_code = message.text.split()[1]
        await state.update_data(survey_code=survey_code)
        await message.answer(
            MESSAGES['welcome'][None],
            reply_markup=get_language_keyboard()
        )
    else:
        # Regular start command
        await message.answer(
            MESSAGES['welcome'][None],
            reply_markup=get_language_keyboard()
        )

@router.callback_query(lambda c: c.data.startswith("lang_"))
async def process_language_selection(callback: CallbackQuery, state: FSMContext):
    """Handle language selection"""
    language = callback.data.replace("lang_", "")
    await state.update_data(language=language)
    
    # Check if this is a survey participant or creator
    user_data = await state.get_data()
    if 'survey_code' in user_data:
        # This is a survey participant
        survey_code = user_data['survey_code']
        await callback.message.answer(
            MESSAGES['name'][language]
        )
        await state.set_state(SurveyStates.waiting_for_name)
    else:
        # This is a potential survey creator
        await callback.message.answer(
            MESSAGES['welcome'][language],
            reply_markup=get_start_keyboard(language)
        )
    
    await callback.answer()

@router.callback_query(F.data == "create_survey")
async def create_survey_handler(callback: CallbackQuery, state: FSMContext):
    """Handle survey creation"""
    user_data = await state.get_data()
    language = user_data.get('language', 'ru')
    
    # Here will be payment processing
    survey_code = await create_survey(callback.from_user.id)
    survey_link = f"t.me/giftylydias_Bot?start={survey_code}"
    
    if language == 'ru':
        message_text = (
            f"Вот твоя персональная ссылка:\n{survey_link}\n\n"
            "Отправь её другу, чтобы узнать о его предпочтениях!"
        )
    else:
        message_text = (
            f"Мінекі сіздің жеке сілтемеңіз:\n{survey_link}\n\n"
            "Досыңызға жіберіңіз, оның қалауын білу үшін!"
        )
    
    await callback.message.answer(message_text)
    await callback.answer()