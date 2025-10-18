import random
import string
from sqlalchemy import select
from src.database.database import AsyncSessionLocal
from src.database.models import User, Survey, SurveyResponse
from src.services.redis_service import save_active_survey

async def generate_unique_code(length: int = 6) -> str:
    """Generate a unique code for the survey"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

async def create_survey(telegram_id: int) -> str:
    """Create a new survey for user"""
    async with AsyncSessionLocal() as session:
        # Get or create user
        stmt = select(User).where(User.telegram_id == telegram_id)
        result = await session.execute(stmt)
        user = result.scalar_one_or_none()
        
        if not user:
            user = User(telegram_id=telegram_id)
            session.add(user)
            await session.flush()
        
        # Create survey
        unique_code = await generate_unique_code()
        survey = Survey(
            creator_telegram_id=telegram_id,  # Используем telegram_id напрямую
            unique_code=unique_code
        )
        session.add(survey)
        await session.commit()
        
        # Save to Redis
        await save_active_survey(telegram_id, unique_code)
        
        return unique_code

async def save_survey_response(survey_code: str, data: dict):
    """Save survey response"""
    async with AsyncSessionLocal() as session:
        # Get survey by code
        stmt = select(Survey).where(Survey.unique_code == survey_code)
        result = await session.execute(stmt)
        survey = result.scalar_one_or_none()
        
        if survey:
            response = SurveyResponse(
                survey_id=survey.id,
                name=data.get('name'),
                holiday=data.get('holiday'),
                age=data.get('age'),
                interests=','.join(data.get('interests', [])),
                hobby=data.get('hobby'),
                gift_preferences=','.join(data.get('gift_preferences', [])),
                wishlist=data.get('wishlist'),
                dislikes=data.get('dislikes'),
                budget=data.get('budget'),
                links=data.get('links')
            )
            session.add(response)
            await session.commit()
            
            # Возвращаем Telegram ID создателя опроса
            return survey.creator_telegram_id

async def get_survey_results(survey_code: str) -> dict:
    """Get survey results by code"""
    async with AsyncSessionLocal() as session:
        # Получаем опрос и его ответы
        stmt = select(Survey).where(Survey.unique_code == survey_code)
        result = await session.execute(stmt)
        survey = result.scalar_one_or_none()
        
        if not survey:
            return None
            
        stmt = select(SurveyResponse).where(SurveyResponse.survey_id == survey.id)
        result = await session.execute(stmt)
        response = result.scalar_one_or_none()
        
        if not response:
            return None
            
        return {
            'name': response.name,
            'holiday': response.holiday,
            'age': response.age,
            'interests': response.interests.split(',') if response.interests else [],
            'hobby': response.hobby,
            'gift_preferences': response.gift_preferences.split(',') if response.gift_preferences else [],
            'wishlist': response.wishlist,
            'dislikes': response.dislikes,
            'budget': response.budget,
            'links': response.links
        }