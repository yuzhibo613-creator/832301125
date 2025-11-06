from flask import Blueprint, request, jsonify
from ..service.contact_service import ContactService

# 创建蓝图
contacts_bp = Blueprint('contacts', __name__)
contact_service = ContactService()

@contacts_bp.route('/contacts', methods=['GET'])
def get_contacts():
    """获取所有联系人"""
    try:
        # 检查是否有搜索参数
        query = request.args.get('q')
        if query:
            contacts = contact_service.search_contacts(query)
        else:
            contacts = contact_service.get_all_contacts()
        return jsonify(contacts), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@contacts_bp.route('/contacts/<int:contact_id>', methods=['GET'])
def get_contact(contact_id):
    """根据ID获取联系人"""
    try:
        contact = contact_service.get_contact_by_id(contact_id)
        return jsonify(contact), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@contacts_bp.route('/contacts', methods=['POST'])
def create_contact():
    """创建新联系人"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': '请求数据不能为空'}), 400
        
        contact = contact_service.create_contact(data)
        return jsonify(contact), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@contacts_bp.route('/contacts/<int:contact_id>', methods=['PUT'])
def update_contact(contact_id):
    """更新联系人信息"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': '请求数据不能为空'}), 400
        
        contact = contact_service.update_contact(contact_id, data)
        return jsonify(contact), 200
    except ValueError as e:
        if '不存在' in str(e):
            return jsonify({'error': str(e)}), 404
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@contacts_bp.route('/contacts/<int:contact_id>', methods=['DELETE'])
def delete_contact(contact_id):
    """删除联系人"""
    try:
        contact_service.delete_contact(contact_id)
        return jsonify({'message': '联系人删除成功'}), 200
    except ValueError as e:
        if '不存在' in str(e):
            return jsonify({'error': str(e)}), 404
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500