from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from src.services.survey_service import save_survey_response, get_survey_results
from src.services.redis_service import get_survey_creator
from src.keyboards.keyboards import (
    get_categories_keyboard,
    get_gift_types_keyboard,
    get_budget_keyboard
)
from src.texts import MESSAGES, Language, CATEGORIES, format_survey_results

router = Router()

class SurveyStates(StatesGroup):
    waiting_for_name = State()
    waiting_for_holiday = State()
    waiting_for_age = State()
    waiting_for_interests = State()
    waiting_for_hobby = State()
    waiting_for_gift_preferences = State()
    waiting_for_wishlist = State()
    waiting_for_dislikes = State()
    waiting_for_budget = State()
    waiting_for_links = State()

@router.message(lambda message: message.text.startswith("/start "))
async def start_survey(message: Message, state: FSMContext):
    """Handle survey start with unique code"""
    survey_code = message.text.split()[1]
    await state.update_data(survey_code=survey_code)
    
    # Get language from user data or default to None for language selection
    user_data = await state.get_data()
    language = user_data.get('language')
    
    await message.answer(
        MESSAGES['name'][language],
        reply_markup=None  # Remove any existing keyboard
    )
    await state.set_state(SurveyStates.waiting_for_name)

@router.message(SurveyStates.waiting_for_name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    user_data = await state.get_data()
    language = user_data['language']
    
    await message.answer(MESSAGES['holiday'][language])
    await state.set_state(SurveyStates.waiting_for_holiday)

@router.message(SurveyStates.waiting_for_holiday)
async def process_holiday(message: Message, state: FSMContext):
    await state.update_data(holiday=message.text)
    user_data = await state.get_data()
    language = user_data['language']
    
    await message.answer(MESSAGES['age'][language])
    await state.set_state(SurveyStates.waiting_for_age)

@router.message(SurveyStates.waiting_for_age)
async def process_age(message: Message, state: FSMContext):
    try:
        age = int(message.text)
        await state.update_data(age=age)
    except ValueError:
        await state.update_data(age=0)  # Default value if not a number
    
    user_data = await state.get_data()
    language = user_data['language']
    
    await message.answer(
        MESSAGES['interests'][language],
        reply_markup=get_categories_keyboard(language)
    )
    await state.set_state(SurveyStates.waiting_for_interests)

@router.callback_query(lambda c: c.data.startswith("category_"))
async def process_category(callback: CallbackQuery, state: FSMContext):
    user_data = await state.get_data()
    language = user_data.get('language', 'ru')
    interests = user_data.get('interests', [])
    
    category = callback.data.replace("category_", "")
    if category not in interests:
        interests.append(category)
        await state.update_data(interests=interests)
        
        # Показываем пользователю выбранную категорию
        category_text = next((text for code, text in CATEGORIES[language] if code == category), None)
        if category_text:
            await callback.answer(f"✅ {category_text}")
        
        # если это последняя категория или пользователь выбрал достаточно
        if len(interests) >= 3:
            await callback.message.answer(MESSAGES['hobby'][language])
            await state.set_state(SurveyStates.waiting_for_hobby)
        else:
            # Показываем сколько еще категорий нужно выбрать
            remaining = 3 - len(interests)
            await callback.answer(
                f"Выберите ещё {remaining} категории" if 1 < remaining < 5
                else "Выберите ещё 1 категорию" if remaining == 1
                else f"Выберите ещё {remaining} категорий",
                show_alert=False
            )
    else:
        await callback.answer("Эта категория уже выбрана", show_alert=True)

@router.message(SurveyStates.waiting_for_hobby)
async def process_hobby(message: Message, state: FSMContext):
    await state.update_data(hobby=message.text)
    user_data = await state.get_data()
    language = user_data['language']
    
    await message.answer(
        MESSAGES['gift_preferences'][language],
        reply_markup=get_gift_types_keyboard(language)
    )
    await state.set_state(SurveyStates.waiting_for_gift_preferences)

@router.callback_query(lambda c: c.data.startswith("gift_type_"))
async def process_gift_type(callback: CallbackQuery, state: FSMContext):
    gift_type = callback.data.replace("gift_type_", "")
    await state.update_data(gift_preferences=[gift_type])
    
    user_data = await state.get_data()
    language = user_data['language']
    
    await callback.message.answer(MESSAGES['wishlist'][language])
    await state.set_state(SurveyStates.waiting_for_wishlist)
    await callback.answer()

@router.message(SurveyStates.waiting_for_wishlist)
async def process_wishlist(message: Message, state: FSMContext):
    await state.update_data(wishlist=message.text)
    user_data = await state.get_data()
    language = user_data['language']
    
    await message.answer(MESSAGES['dislikes'][language])
    await state.set_state(SurveyStates.waiting_for_dislikes)

@router.message(SurveyStates.waiting_for_dislikes)
async def process_dislikes(message: Message, state: FSMContext):
    await state.update_data(dislikes=message.text)
    user_data = await state.get_data()
    language = user_data['language']
    
    await message.answer(
        MESSAGES['budget'][language],
        reply_markup=get_budget_keyboard(language)
    )
    await state.set_state(SurveyStates.waiting_for_budget)

@router.callback_query(lambda c: c.data.startswith("budget_"))
async def process_budget(callback: CallbackQuery, state: FSMContext):
    budget = callback.data.replace("budget_", "")
    await state.update_data(budget=budget)
    
    user_data = await state.get_data()
    language = user_data['language']
    
    await callback.message.answer(MESSAGES['links'][language])
    await state.set_state(SurveyStates.waiting_for_links)
    await callback.answer()

@router.message(SurveyStates.waiting_for_links)
async def process_links(message: Message, state: FSMContext, bot):
    await state.update_data(links=message.text)
    user_data = await state.get_data()
    language = user_data.get('language', 'ru')
    survey_code = user_data['survey_code']

    # Save survey response and get creator's ID
    creator_id = await save_survey_response(survey_code, user_data)
    
    # Thank the user
    await message.answer(MESSAGES['thank_you'][language])
    
    # Get survey results in formatted form
    results = await get_survey_results(survey_code)
    if results and creator_id:
        # Send results to survey creator
        formatted_results = format_survey_results(results, language)
        try:
            await bot.send_message(
                creator_id,
                "🎁 Получены ответы на ваш опрос!\n\n" + formatted_results
            )
        except Exception as e:
            print(f"Error sending notification to creator_id={creator_id}: {e}")
            # Если не удалось отправить сообщение, сохраним его для последующей отправки
            # или можем отправить администратору бота
            admin_id = 123456789  # Замените на ваш Telegram ID
            try:
                await bot.send_message(
                    admin_id,
                    f"❌ Не удалось отправить результаты опроса создателю (id={creator_id}).\n\n" + formatted_results
                )
            except:
                pass
    
    # Clear the state
    await state.clear()