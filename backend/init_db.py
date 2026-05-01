"""初始化数据库并添加示例数据"""
import sys
sys.path.insert(0, '.')
from app import create_app
from app.models import db
from app.models.user import User
from app.models.category import Category
from app.models.dish import Dish

app = create_app()

with app.app_context():
    db.create_all()
    print('数据库表已创建')

    if not Category.query.first():
        categories = [
            Category(name='热菜', sort_order=1),
            Category(name='凉菜', sort_order=2),
            Category(name='汤品', sort_order=3),
            Category(name='主食', sort_order=4),
            Category(name='饮品', sort_order=5),
            Category(name='甜品', sort_order=6),
        ]
        db.session.add_all(categories)
        db.session.flush()

        dishes = [
            Dish(name='宫保鸡丁', price=32, description='鸡丁嫩滑，花生酥脆，麻辣鲜香', image='',
                 category_id=categories[0].id, taste='咸,辣,鲜', cuisine='川菜', calories='中等',
                 spiciness=2, cooking_method='炒', is_recommended=True),
            Dish(name='鱼香肉丝', price=28, description='酸甜微辣，下饭神器', image='',
                 category_id=categories[0].id, taste='甜,咸,酸,辣', cuisine='川菜', calories='中等',
                 spiciness=1, cooking_method='炒', is_recommended=True),
            Dish(name='麻婆豆腐', price=22, description='麻辣嫩滑，地道川味', image='',
                 category_id=categories[0].id, taste='咸,辣', cuisine='川菜', calories='低热量',
                 spiciness=3, cooking_method='炖', is_vegetarian=True),
            Dish(name='白灼西兰花', price=18, description='清爽健康，原汁原味', image='',
                 category_id=categories[0].id, taste='清淡,鲜', cuisine='粤菜', calories='低热量',
                 spiciness=0, cooking_method='煮', is_vegetarian=True, is_recommended=True),
            Dish(name='红烧排骨', price=45, description='酱香浓郁，肉质酥烂', image='',
                 category_id=categories[0].id, taste='咸,甜', cuisine='鲁菜', calories='高热量',
                 spiciness=0, cooking_method='炖'),
            Dish(name='清蒸鲈鱼', price=58, description='鲜嫩可口，原味呈现', image='',
                 category_id=categories[0].id, taste='鲜,清淡', cuisine='粤菜', calories='低热量',
                 spiciness=0, cooking_method='蒸', is_recommended=True),

            Dish(name='拍黄瓜', price=12, description='蒜香清爽，夏日必备', image='',
                 category_id=categories[1].id, taste='咸,酸', cuisine='其他', calories='低热量',
                 spiciness=0, cooking_method='凉拌', is_vegetarian=True),
            Dish(name='口水鸡', price=32, description='麻辣鲜香，回味无穷', image='',
                 category_id=categories[1].id, taste='咸,辣,鲜', cuisine='川菜', calories='中等',
                 spiciness=3, cooking_method='凉拌'),
            Dish(name='皮蛋豆腐', price=16, description='嫩滑清爽，经典凉菜', image='',
                 category_id=categories[1].id, taste='清淡,咸', cuisine='其他', calories='低热量',
                 spiciness=0, cooking_method='凉拌', is_vegetarian=True),

            Dish(name='酸辣汤', price=20, description='开胃暖身，酸辣适口', image='',
                 category_id=categories[2].id, taste='酸,辣', cuisine='川菜', calories='低热量',
                 spiciness=1, cooking_method='煮'),
            Dish(name='番茄蛋花汤', price=18, description='酸甜可口，家常美味', image='',
                 category_id=categories[2].id, taste='酸,鲜', cuisine='其他', calories='低热量',
                 spiciness=0, cooking_method='煮', is_vegetarian=True, is_recommended=True),

            Dish(name='扬州炒饭', price=22, description='粒粒分明，配料丰富', image='',
                 category_id=categories[3].id, taste='咸,鲜', cuisine='苏菜', calories='中等',
                 spiciness=0, cooking_method='炒'),
            Dish(name='担担面', price=18, description='麻辣鲜香，劲道十足', image='',
                 category_id=categories[3].id, taste='咸,辣', cuisine='川菜', calories='中等',
                 spiciness=2, cooking_method='煮', is_recommended=True),
            Dish(name='牛肉拉面', price=25, description='汤浓面劲，大片牛肉', image='',
                 category_id=categories[3].id, taste='咸,鲜', cuisine='其他', calories='中等',
                 spiciness=0, cooking_method='煮'),
            Dish(name='日式寿司拼盘', price=48, description='新鲜刺身，精致日料', image='',
                 category_id=categories[3].id, taste='鲜,清淡', cuisine='日料', calories='低热量',
                 spiciness=0, cooking_method='其他'),

            Dish(name='冰镇可乐', price=6, description='经典快乐水', image='',
                 category_id=categories[4].id, taste='甜', cuisine='其他', calories='高热量',
                 spiciness=0, cooking_method='其他'),
            Dish(name='鲜榨橙汁', price=12, description='现榨鲜橙，维C满满', image='',
                 category_id=categories[4].id, taste='甜,酸', cuisine='其他', calories='低热量',
                 spiciness=0, cooking_method='其他', is_recommended=True),
            Dish(name='珍珠奶茶', price=15, description='Q弹珍珠，丝滑奶茶', image='',
                 category_id=categories[4].id, taste='甜', cuisine='其他', calories='高热量',
                 spiciness=0, cooking_method='其他'),

            Dish(name='芒果慕斯', price=22, description='入口即化，果香浓郁', image='',
                 category_id=categories[5].id, taste='甜', cuisine='其他', calories='高热量',
                 spiciness=0, cooking_method='其他', is_recommended=True),
            Dish(name='椰汁西米露', price=16, description='清甜爽口，椰香四溢', image='',
                 category_id=categories[5].id, taste='甜', cuisine='东南亚', calories='中等',
                 spiciness=0, cooking_method='煮'),
        ]
        db.session.add_all(dishes)
        print(f'添加了 {len(categories)} 个分类, {len(dishes)} 个菜品')

    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', phone='13800000000', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        print('管理员: admin / admin123')

    db.session.commit()
    print('初始化完成!')
