from app.models import db


class Dish(db.Model):
    __tablename__ = 'dishes'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    image = db.Column(db.String(500), default='')
    description = db.Column(db.String(500), default='')
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'), nullable=False)

    taste = db.Column(db.String(200), default='')
    cuisine = db.Column(db.String(50), default='')
    calories = db.Column(db.String(10), default='medium')
    spiciness = db.Column(db.Integer, default=0)
    cooking_method = db.Column(db.String(20), default='')
    is_vegetarian = db.Column(db.Boolean, default=False)
    is_recommended = db.Column(db.Boolean, default=False)

    is_available = db.Column(db.Boolean, default=True)

    def get_taste_list(self):
        return [t.strip() for t in self.taste.split(',') if t.strip()] if self.taste else []

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'price': self.price,
            'image': self.image,
            'description': self.description,
            'category_id': self.category_id,
            'category_name': self.category.name if self.category else None,
            'taste': self.get_taste_list(),
            'cuisine': self.cuisine,
            'calories': self.calories,
            'spiciness': self.spiciness,
            'cooking_method': self.cooking_method,
            'is_vegetarian': self.is_vegetarian,
            'is_recommended': self.is_recommended,
            'is_available': self.is_available
        }
