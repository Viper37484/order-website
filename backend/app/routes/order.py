from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity, verify_jwt_in_request, get_jwt
from app.models import db
from app.models.order import Order

order_bp = Blueprint('order', __name__)


def _get_user_id():
    try:
        verify_jwt_in_request(optional=True)
        identity = get_jwt_identity()
        return int(identity) if identity else None
    except Exception:
        return None


@order_bp.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    items = data.get('items', [])
    table_number = data.get('table_number', '')
    total_price = data.get('total_price', 0)

    if not items:
        return jsonify({'code': 400, 'msg': '请选择菜品'}), 400

    order = Order(table_number=table_number, total_price=total_price)
    order.set_items(items)

    user_id = _get_user_id()
    if user_id:
        order.user_id = user_id

    db.session.add(order)
    db.session.commit()

    return jsonify({'code': 200, 'msg': '下单成功', 'data': order.to_dict()})


@order_bp.route('/orders', methods=['GET'])
def get_my_orders():
    user_id = _get_user_id()
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 10, type=int)

    query = Order.query
    if user_id:
        query = query.filter_by(user_id=user_id)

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


@order_bp.route('/orders/<int:order_id>', methods=['GET'])
def get_order_detail(order_id):
    order = Order.query.get(order_id)
    if not order:
        return jsonify({'code': 404, 'msg': '订单不存在'}), 404
    return jsonify({'code': 200, 'data': order.to_dict()})
