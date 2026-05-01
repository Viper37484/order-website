from flask import Blueprint, request, jsonify
from app.models import db
from app.models.category import Category
from app.models.dish import Dish

menu_bp = Blueprint('menu', __name__)

TASTE_OPTIONS = ['甜', '咸', '酸', '辣', '苦', '清淡', '鲜']
CUISINE_OPTIONS = ['川菜', '粤菜', '鲁菜', '苏菜', '浙菜', '闽菜', '湘菜', '徽菜', '西餐', '日料', '韩料', '东南亚', '其他']
CALORIE_OPTIONS = ['低热量', '中等', '高热量']
METHOD_OPTIONS = ['炒', '煮', '蒸', '烤', '炸', '炖', '凉拌', '其他']


@menu_bp.route('/categories', methods=['GET'])
def get_categories():
    categories = Category.query.order_by(Category.sort_order).all()
    return jsonify({'code': 200, 'data': [c.to_dict() for c in categories]})


@menu_bp.route('/dishes', methods=['GET'])
def get_dishes():
    category_id = request.args.get('category_id', type=int)
    keyword = request.args.get('keyword', '').strip()
    taste = request.args.get('taste', '').strip()
    cuisine = request.args.get('cuisine', '').strip()
    calories = request.args.get('calories', '').strip()
    spiciness = request.args.get('spiciness', type=int)
    cooking_method = request.args.get('cooking_method', '').strip()
    is_vegetarian = request.args.get('is_vegetarian', type=int)
    is_recommended = request.args.get('is_recommended', type=int)
    sort_by = request.args.get('sort_by', 'default')
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 20, type=int)

    query = Dish.query.filter_by(is_available=True)

    if category_id:
        query = query.filter_by(category_id=category_id)
    if keyword:
        query = query.filter(
            db.or_(
                Dish.name.like(f'%{keyword}%'),
                Dish.description.like(f'%{keyword}%')
            )
        )
    if taste:
        query = query.filter(Dish.taste.like(f'%{taste}%'))
    if cuisine:
        query = query.filter_by(cuisine=cuisine)
    if calories:
        query = query.filter_by(calories=calories)
    if spiciness is not None:
        query = query.filter_by(spiciness=spiciness)
    if cooking_method:
        query = query.filter_by(cooking_method=cooking_method)
    if is_vegetarian is not None:
        query = query.filter_by(is_vegetarian=bool(is_vegetarian))
    if is_recommended is not None:
        query = query.filter_by(is_recommended=bool(is_recommended))

    if sort_by == 'price_asc':
        query = query.order_by(Dish.price.asc())
    elif sort_by == 'price_desc':
        query = query.order_by(Dish.price.desc())
    elif sort_by == 'recommended':
        query = query.order_by(Dish.is_recommended.desc(), Dish.id.desc())
    else:
        query = query.order_by(Dish.id.desc())

    total = query.count()
    dishes = query.offset((page - 1) * page_size).limit(page_size).all()

    return jsonify({
        'code': 200,
        'data': {
            'list': [d.to_dict() for d in dishes],
            'total': total,
            'page': page,
            'page_size': page_size
        }
    })


@menu_bp.route('/dishes/<int:dish_id>', methods=['GET'])
def get_dish_detail(dish_id):
    dish = Dish.query.get(dish_id)
    if not dish:
        return jsonify({'code': 404, 'msg': '菜品不存在'}), 404
    return jsonify({'code': 200, 'data': dish.to_dict()})


@menu_bp.route('/filter-options', methods=['GET'])
def get_filter_options():
    return jsonify({
        'code': 200,
        'data': {
            'tastes': TASTE_OPTIONS,
            'cuisines': CUISINE_OPTIONS,
            'calories_options': CALORIE_OPTIONS,
            'spiciness_options': [
                {'value': 0, 'label': '不辣'},
                {'value': 1, 'label': '微辣'},
                {'value': 2, 'label': '中辣'},
                {'value': 3, 'label': '辣'},
                {'value': 4, 'label': '变态辣'}
            ],
            'method_options': METHOD_OPTIONS
        }
    })
