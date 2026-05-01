from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity
from app.models import db
from app.models.user import User
from app.models.order import Order
from app.utils.auth import login_required

user_bp = Blueprint('user', __name__)


@user_bp.route('/profile', methods=['GET'])
@login_required
def get_profile():
    user_id = get_jwt_identity()
    user = User.query.get(int(user_id))
    if not user:
        return jsonify({'code': 404, 'msg': '用户不存在'}), 404
    return jsonify({'code': 200, 'data': user.to_dict()})


@user_bp.route('/profile', methods=['PUT'])
@login_required
def update_profile():
    user_id = get_jwt_identity()
    user = User.query.get(int(user_id))
    if not user:
        return jsonify({'code': 404, 'msg': '用户不存在'}), 404

    data = request.get_json()
    if 'phone' in data:
        user.phone = data['phone']
    if 'password' in data and data['password']:
        user.set_password(data['password'])

    db.session.commit()
    return jsonify({'code': 200, 'msg': '更新成功', 'data': user.to_dict()})


@user_bp.route('/orders', methods=['GET'])
@login_required
def get_my_orders():
    user_id = get_jwt_identity()
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 10, type=int)

    query = Order.query.filter_by(user_id=int(user_id))
    total = query.count()
    orders = query.order_by(Order.created_at.desc()).offset(
        (page - 1) * page_size
    ).limit(page_size).all()

    return jsonify({
        'code': 200,
        'data': {
            'list': [o.to_dict() for o in orders],
            'total': total,
            'page': page,
            'page_size': page_size
        }
    })
