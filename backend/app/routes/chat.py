import os
import json
import requests
from flask import Blueprint, request, jsonify, Response, stream_with_context
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from app.models import db
from app.models.chat import ChatMessage

chat_bp = Blueprint('chat', __name__)

AI_API_BASE_URL = os.environ.get('AI_API_BASE_URL', 'https://api.openai.com/v1')
AI_API_KEY = os.environ.get('AI_API_KEY', '')
AI_MODEL = os.environ.get('AI_MODEL', 'gpt-3.5-turbo')
SYSTEM_PROMPT = """你是一个餐厅点餐助手。你可以帮用户：
1. 推荐菜品（根据口味、人数等）
2. 解答菜品相关问题
3. 提供点餐建议
请用中文回复，语气亲切友好。"""


def _get_user_id():
    try:
        verify_jwt_in_request(optional=True)
        identity = get_jwt_identity()
        return int(identity) if identity else None
    except Exception:
        return None


@chat_bp.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '').strip()
    if not user_message:
        return jsonify({'code': 400, 'msg': '消息不能为空'}), 400

    user_id = _get_user_id()
    stream = data.get('stream', False)

    ChatMessage(user_id=user_id, role='user', content=user_message).save_simple()

    if not AI_API_KEY:
        reply = 'AI服务未配置，请联系管理员设置 AI_API_KEY 环境变量'
        ChatMessage(user_id=user_id, role='assistant', content=reply).save_simple()
        return jsonify({'code': 200, 'data': {'reply': reply}})

    try:
        history = []
        if user_id:
            messages = ChatMessage.query.filter_by(user_id=user_id) \
                .order_by(ChatMessage.created_at.desc()).limit(20).all()
            for m in reversed(messages):
                history.append({'role': m.role, 'content': m.content})

        chat_messages = [{'role': 'system', 'content': SYSTEM_PROMPT}]
        chat_messages.extend(history)
        if not any(m['role'] == 'user' and m['content'] == user_message for m in history):
            chat_messages.append({'role': 'user', 'content': user_message})

        req_body = {
            'model': AI_MODEL,
            'messages': chat_messages,
            'stream': stream
        }

        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {AI_API_KEY}'
        }

        if stream:
            return Response(
                stream_with_context(_stream_chat(AI_API_BASE_URL, headers, req_body, user_id)),
                content_type='text/event-stream'
            )
        else:
            resp = requests.post(
                f'{AI_API_BASE_URL}/chat/completions',
                headers=headers,
                json=req_body,
                timeout=60
            )
            resp.raise_for_status()
            result = resp.json()
            reply = result['choices'][0]['message']['content']
            ChatMessage(user_id=user_id, role='assistant', content=reply).save_simple()
            return jsonify({'code': 200, 'data': {'reply': reply}})

    except requests.exceptions.Timeout:
        return jsonify({'code': 500, 'msg': 'AI 响应超时，请重试'}), 500
    except requests.exceptions.RequestException as e:
        return jsonify({'code': 500, 'msg': f'AI 请求失败: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'code': 500, 'msg': f'服务错误: {str(e)}'}), 500


def _stream_chat(base_url, headers, body, user_id):
    full_reply = ''
    try:
        resp = requests.post(
            f'{base_url}/chat/completions',
            headers=headers,
            json=body,
            timeout=120,
            stream=True
        )
        resp.raise_for_status()
        for line in resp.iter_lines():
            if not line:
                continue
            line = line.decode('utf-8')
            if line.startswith('data: '):
                data_str = line[6:]
                if data_str == '[DONE]':
                    break
                try:
                    chunk = json.loads(data_str)
                    delta = chunk['choices'][0].get('delta', {})
                    content = delta.get('content', '')
                    if content:
                        full_reply += content
                        yield f'data: {json.dumps({"content": content}, ensure_ascii=False)}\n\n'
                except (json.JSONDecodeError, KeyError, IndexError):
                    pass
        yield 'data: [DONE]\n\n'
    except Exception as e:
        yield f'data: {json.dumps({"error": str(e)}, ensure_ascii=False)}\n\n'
    finally:
        if full_reply:
            ChatMessage(user_id=user_id, role='assistant', content=full_reply).save_simple()


@chat_bp.route('/chat/history', methods=['GET'])
def get_history():
    user_id = _get_user_id()
    if not user_id:
        return jsonify({'code': 200, 'data': []})

    messages = ChatMessage.query.filter_by(user_id=user_id) \
        .order_by(ChatMessage.created_at.asc()).all()
    return jsonify({'code': 200, 'data': [m.to_dict() for m in messages]})


@chat_bp.route('/chat/history', methods=['DELETE'])
def clear_history():
    user_id = _get_user_id()
    if user_id:
        ChatMessage.query.filter_by(user_id=user_id).delete()
        db.session.commit()
    return jsonify({'code': 200, 'msg': '已清除'})
