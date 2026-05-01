from datetime import datetime
from app.models import db
import json


class Order(db.Model):
    __tablename__ = 'orders'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    table_number = db.Column(db.String(20), default='')
    items = db.Column(db.Text, default='[]')
    total_price = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.now)

    def get_items(self):
        return json.loads(self.items) if self.items else []

    def set_items(self, items_list):
        self.items = json.dumps(items_list, ensure_ascii=False)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'username': self.user.username if self.user else '',
            'table_number': self.table_number,
            'items': self.get_items(),
            'total_price': self.total_price,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
