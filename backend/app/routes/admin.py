from flask import Blueprint, request, jsonify
from app.models import db
from app.models.category import Category
from app.models.dish import Dish
from app.models.order import Order
from app.utils.auth import admin_required

admin_bp = Blueprint('admin', __name__)


@admin_bp.route('/categories', methods=['GET'])
@admin_required
def get_categories():
    categories = Category.query.order_by(Category.sort_order).all()
    return jsonify({'code': 200, 'data': [c.to_dict() for c in categories]})


@admin_bp.route('/categories', methods=['POST'])
@admin_required
def create_category():
    data = request.get_json()
    name = data.get('name', '').strip()
    if not name:
        return jsonify({'code': 400, 'msg': '名称不能为空'}), 400
    category = Category(name=name, sort_order=data.get('sort_order', 0))
    db.session.add(category)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '创建成功', 'data': category.to_dict()})


@admin_bp.route('/categories/<int:cat_id>', methods=['PUT'])
@admin_required
def update_category(cat_id):
    category = Category.query.get(cat_id)
    if not category:
        return jsonify({'code': 404, 'msg': '分类不存在'}), 404
    data = request.get_json()
    if 'name' in data:
        category.name = data['name'].strip()
    if 'sort_order' in data:
        category.sort_order = data['sort_order']
    db.session.commit()
    return jsonify({'code': 200, 'msg': '更新成功', 'data': category.to_dict()})


@admin_bp.route('/categories/<int:cat_id>', methods=['DELETE'])
@admin_required
def delete_category(cat_id):
    category = Category.query.get(cat_id)
    if not category:
        return jsonify({'code': 404, 'msg': '分类不存在'}), 404
    db.session.delete(category)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


@admin_bp.route('/dishes', methods=['GET'])
@admin_required
def get_dishes():
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 20, type=int)
    query = Dish.query
    total = query.count()
    dishes = query.order_by(Dish.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return jsonify({
        'code': 200,
        'data': {'list': [d.to_dict() for d in dishes], 'total': total, 'page': page, 'page_size': page_size}
    })


@admin_bp.route('/dishes', methods=['POST'])
@admin_required
def create_dish():
    data = request.get_json()
    name = data.get('name', '').strip()
    if not name:
        return jsonify({'code': 400, 'msg': '菜品名称不能为空'}), 400

    dish = Dish(
        name=name,
        price=data.get('price', 0),
        image=data.get('image', ''),
        description=data.get('description', ''),
        category_id=data.get('category_id'),
        taste=','.join(data.get('taste', [])) if isinstance(data.get('taste'), list) else data.get('taste', ''),
        cuisine=data.get('cuisine', ''),
        calories=data.get('calories', 'medium'),
        spiciness=data.get('spiciness', 0),
        cooking_method=data.get('cooking_method', ''),
        is_vegetarian=data.get('is_vegetarian', False),
        is_recommended=data.get('is_recommended', False),
        is_available=data.get('is_available', True)
    )
    db.session.add(dish)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '添加成功', 'data': dish.to_dict()})


@admin_bp.route('/dishes/<int:dish_id>', methods=['PUT'])
@admin_required
def update_dish(dish_id):
    dish = Dish.query.get(dish_id)
    if not dish:
        return jsonify({'code': 404, 'msg': '菜品不存在'}), 404

    data = request.get_json()
    for field in ['name', 'price', 'image', 'description', 'category_id',
                   'cuisine', 'calories', 'cooking_method']:
        if field in data:
            setattr(dish, field, data[field])

    for bool_field in ['is_available', 'is_vegetarian', 'is_recommended']:
        if bool_field in data:
            setattr(dish, bool_field, bool(data[bool_field]))

    if 'taste' in data:
        dish.taste = ','.join(data['taste']) if isinstance(data['taste'], list) else data['taste']
    if 'spiciness' in data:
        dish.spiciness = int(data['spiciness'])

    db.session.commit()
    return jsonify({'code': 200, 'msg': '更新成功', 'data': dish.to_dict()})


@admin_bp.route('/dishes/<int:dish_id>', methods=['DELETE'])
@admin_required
def delete_dish(dish_id):
    dish = Dish.query.get(dish_id)
    if not dish:
        return jsonify({'code': 404, 'msg': '菜品不存在'}), 404
    db.session.delete(dish)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


@admin_bp.route('/orders', methods=['GET'])
@admin_required
def get_orders():
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 10, type=int)
    status = request.args.get('status', '')
    query = Order.query
    if status:
        query = query.filter_by(status=status)
    total = query.count()
    orders = query.order_by(Order.created_at.desc()).offset((page - 1) * page_size).limit(page_size).all()
    return jsonify({
        'code': 200,
        'data': {'list': [o.to_dict() for o in orders], 'total': total, 'page': page, 'page_size': page_size}
    })


@admin_bp.route('/orders/<int:order_id>/status', methods=['PUT'])
@admin_required
def update_order_status(order_id):
    order = Order.query.get(order_id)
    if not order:
        return jsonify({'code': 404, 'msg': '订单不存在'}), 404
    data = request.get_json()
    status = data.get('status')
    if status not in ['pending', 'confirmed', 'completed', 'cancelled']:
        return jsonify({'code': 400, 'msg': '无效的状态'}), 400
    order.status = status
    db.session.commit()
    return jsonify({'code': 200, 'msg': '更新成功', 'data': order.to_dict()})


@admin_bp.route('/stats', methods=['GET'])
@admin_required
def get_stats():
    dish_count = Dish.query.count()
    order_count = Order.query.count()
    pending_count = Order.query.filter_by(status='pending').count()
    completed_count = Order.query.filter_by(status='completed').count()
    total_revenue = db.session.query(db.func.sum(Order.total_price)).filter(
        Order.status == 'completed').scalar() or 0
    return jsonify({
        'code': 200,
        'data': {
            'dish_count': dish_count,
            'order_count': order_count,
            'pending_count': pending_count,
            'completed_count': completed_count,
            'total_revenue': round(total_revenue, 2)
        }
    })
