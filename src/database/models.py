from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import json

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True)
    language = Column(String(2))  # 'ru' или 'kz'
    created_at = Column(DateTime, default=datetime.utcnow)

class Survey(Base):
    __tablename__ = "surveys"

    id = Column(Integer, primary_key=True)
    creator_telegram_id = Column(Integer)  # Telegram ID создателя опроса
    unique_code = Column(String, unique=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    responses = relationship("SurveyResponse", back_populates="survey")

class SurveyResponse(Base):
    __tablename__ = "survey_responses"

    id = Column(Integer, primary_key=True)
    survey_id = Column(Integer, ForeignKey("surveys.id"))
    name = Column(String)
    holiday = Column(String)
    age = Column(Integer)
    interests = Column(String)  # JSON строка
    hobby = Column(String)
    gift_preferences = Column(String)  # JSON строка
    wishlist = Column(String)
    dislikes = Column(String)
    budget = Column(String)
    links = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    survey = relationship("Survey", back_populates="responses")
    
    def set_interests(self, interests_list):
        self.interests = json.dumps(interests_list)
        
    def get_interests(self):
        return json.loads(self.interests) if self.interests else []
        
    def set_gift_preferences(self, preferences_list):
        self.gift_preferences = json.dumps(preferences_list)
        
    def get_gift_preferences(self):
        return json.loads(self.gift_preferences) if self.gift_preferences else []