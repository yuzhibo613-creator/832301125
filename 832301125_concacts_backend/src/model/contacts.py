import sqlite3
import os
from datetime import datetime
from ..config.config import Config

class ContactModel:
    def __init__(self):
        # 确保数据目录存在
        os.makedirs(Config.DATABASE['path'], exist_ok=True)
        self.db_path = os.path.join(Config.DATABASE['path'], Config.DATABASE['name'])
        self._create_table()
    
    def _create_table(self):
        """创建联系人表"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS contacts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT NOT NULL UNIQUE,
                    email TEXT,
                    address TEXT,
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    updated_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
    
    def get_all(self):
        """获取所有联系人"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM contacts ORDER BY created_at DESC')
            return [dict(row) for row in cursor.fetchall()]
    
    def get_by_id(self, contact_id):
        """根据ID获取联系人"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM contacts WHERE id = ?', (contact_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def create(self, contact_data):
        """创建新联系人"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            now = datetime.now().isoformat()
            cursor.execute(
                '''
                INSERT INTO contacts (name, phone, email, address, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
                ''',
                (contact_data['name'], contact_data['phone'], 
                 contact_data.get('email'), contact_data.get('address'), 
                 now, now)
            )
            conn.commit()
            contact_data['id'] = cursor.lastrowid
            contact_data['created_at'] = now
            contact_data['updated_at'] = now
            return contact_data
    
    def update(self, contact_id, contact_data):
        """更新联系人信息"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            now = datetime.now().isoformat()
            cursor.execute(
                '''
                UPDATE contacts 
                SET name = ?, phone = ?, email = ?, address = ?, updated_at = ?
                WHERE id = ?
                ''',
                (contact_data['name'], contact_data['phone'],
                 contact_data.get('email'), contact_data.get('address'),
                 now, contact_id)
            )
            conn.commit()
            if cursor.rowcount > 0:
                contact_data['id'] = contact_id
                contact_data['updated_at'] = now
                # 获取完整的联系人信息，包括创建时间
                return self.get_by_id(contact_id)
            return None
    
    def delete(self, contact_id):
        """删除联系人"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM contacts WHERE id = ?', (contact_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def search(self, query):
        """搜索联系人"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            search_term = f'%{query}%'
            cursor.execute(
                '''
                SELECT * FROM contacts 
                WHERE name LIKE ? OR phone LIKE ? OR email LIKE ? OR address LIKE ?
                ORDER BY created_at DESC
                ''',
                (search_term, search_term, search_term, search_term)
            )
            return [dict(row) for row in cursor.fetchall()]