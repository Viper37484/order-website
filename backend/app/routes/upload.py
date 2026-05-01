import os
import uuid
from flask import Blueprint, request, jsonify, current_app
from app.utils.auth import login_required

upload_bp = Blueprint('upload', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'bmp'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@upload_bp.route('/upload', methods=['POST'])
@login_required
def upload_file():
    if 'file' not in request.files:
        return jsonify({'code': 400, 'msg': '请选择文件'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'code': 400, 'msg': '请选择文件'}), 400

    if not allowed_file(file.filename):
        return jsonify({'code': 400, 'msg': '仅支持图片格式: png, jpg, jpeg, gif, webp'}), 400

    ext = file.filename.rsplit('.', 1)[1].lower()
    filename = f"{uuid.uuid4().hex}.{ext}"
    upload_dir = os.path.join(current_app.config['UPLOAD_FOLDER'])
    os.makedirs(upload_dir, exist_ok=True)

    filepath = os.path.join(upload_dir, filename)
    file.save(filepath)

    url = f"/static/uploads/{filename}"
    return jsonify({'code': 200, 'msg': '上传成功', 'data': {'url': url}})
