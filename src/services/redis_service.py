from datetime import datetime, timedelta
from typing import Dict, Tuple

# In-memory storage for active surveys
# Format: {survey_code: (user_id, expiration_time)}
active_surveys: Dict[str, Tuple[int, datetime]] = {}

async def save_active_survey(user_id: int, survey_code: str):
    """Save active survey in memory"""
    expiration_time = datetime.now() + timedelta(hours=1)
    active_surveys[survey_code] = (user_id, expiration_time)

async def get_survey_creator(survey_code: str) -> int:
    """Get survey creator's ID from memory"""
    if survey_code not in active_surveys:
        return None
    
    user_id, expiration_time = active_surveys[survey_code]
    if datetime.now() > expiration_time:
        await delete_active_survey(survey_code)
        return None
    
    return user_id

async def delete_active_survey(survey_code: str):
    """Delete active survey from memory"""
    if survey_code in active_surveys:
        del active_surveys[survey_code]