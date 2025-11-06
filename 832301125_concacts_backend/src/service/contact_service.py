from ..model.contacts import ContactModel

class ContactService:
    def __init__(self):
        self.contact_model = ContactModel()
    
    def get_all_contacts(self):
        """获取所有联系人"""
        return self.contact_model.get_all()
    
    def get_contact_by_id(self, contact_id):
        """根据ID获取联系人"""
        contact = self.contact_model.get_by_id(contact_id)
        if not contact:
            raise ValueError(f'联系人ID {contact_id} 不存在')
        return contact
    
    def create_contact(self, contact_data):
        """创建新联系人"""
        # 验证必要字段
        if not contact_data.get('name') or not contact_data.get('phone'):
            raise ValueError('姓名和电话号码不能为空')
        
        # 验证电话号码格式（简单验证）
        phone = contact_data['phone']
        if not (phone.isdigit() and len(phone) in [11]):
            raise ValueError('电话号码格式不正确')
        
        try:
            return self.contact_model.create(contact_data)
        except Exception as e:
            if 'UNIQUE constraint failed' in str(e):
                raise ValueError('该电话号码已存在')
            raise
    
    def update_contact(self, contact_id, contact_data):
        """更新联系人信息"""
        # 验证必要字段
        if not contact_data.get('name') or not contact_data.get('phone'):
            raise ValueError('姓名和电话号码不能为空')
        
        # 验证电话号码格式
        phone = contact_data['phone']
        if not (phone.isdigit() and len(phone) in [11]):
            raise ValueError('电话号码格式不正确')
        
        # 检查联系人是否存在
        existing_contact = self.contact_model.get_by_id(contact_id)
        if not existing_contact:
            raise ValueError(f'联系人ID {contact_id} 不存在')
        
        # 检查电话号码是否被其他联系人使用
        all_contacts = self.contact_model.get_all()
        for contact in all_contacts:
            if contact['phone'] == phone and contact['id'] != contact_id:
                raise ValueError('该电话号码已被其他联系人使用')
        
        updated_contact = self.contact_model.update(contact_id, contact_data)
        if not updated_contact:
            raise ValueError(f'更新联系人失败，联系人ID {contact_id} 不存在')
        
        return updated_contact
    
    def delete_contact(self, contact_id):
        """删除联系人"""
        # 检查联系人是否存在
        existing_contact = self.contact_model.get_by_id(contact_id)
        if not existing_contact:
            raise ValueError(f'联系人ID {contact_id} 不存在')
        
        success = self.contact_model.delete(contact_id)
        if not success:
            raise ValueError(f'删除联系人失败，联系人ID {contact_id} 不存在')
        
        return True
    
    def search_contacts(self, query):
        """搜索联系人"""
        if not query:
            return self.contact_model.get_all()
        return self.contact_model.search(query)