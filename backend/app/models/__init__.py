from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from app.models.user import User
from app.models.category import Category
from app.models.dish import Dish
from app.models.order import Order
from app.models.chat import ChatMessage
