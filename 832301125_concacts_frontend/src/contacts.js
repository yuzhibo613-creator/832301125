// API基础URL
const API_BASE_URL = 'http://localhost:3000/api';
// 标记是否使用模拟数据
const USE_MOCK_DATA = true;

// 模拟数据（用于演示）
let contacts = [
    { id: 1, name: '张三', phone: '13800138001', email: 'zhangsan@example.com', address: '北京市朝阳区' },
    { id: 2, name: '李四', phone: '13900139002', email: 'lisi@example.com', address: '上海市浦东新区' },
    { id: 3, name: '王五', phone: '13700137003', email: 'wangwu@example.com', address: '广州市天河区' }
];
let editingId = null;

// DOM元素
const formTitle = document.getElementById('form-title');
const contactId = document.getElementById('contact-id');
const nameInput = document.getElementById('name');
const phoneInput = document.getElementById('phone');
const emailInput = document.getElementById('email');
const addressInput = document.getElementById('address');
const saveBtn = document.getElementById('save-btn');
const cancelBtn = document.getElementById('cancel-btn');
const searchInput = document.getElementById('search-input');
const contactsList = document.getElementById('contacts-list');

// 初始化
function init() {
    // 加载联系人
    loadContacts();
    
    // 事件监听
    saveBtn.addEventListener('click', handleSave);
    cancelBtn.addEventListener('click', handleCancel);
    searchInput.addEventListener('input', handleSearch);
}

// 加载联系人列表
async function loadContacts() {
    if (USE_MOCK_DATA) {
        // 使用模拟数据
        console.log('使用模拟数据');
        renderContactsList();
        return;
    }
    
    try {
        // 尝试从后端API加载
        const response = await fetch(`${API_BASE_URL}/contacts`);
        if (response.ok) {
            contacts = await response.json();
        }
    } catch (error) {
        console.log('使用模拟数据:', error);
    } finally {
        renderContactsList();
    }
}

// 渲染联系人列表
function renderContactsList(filteredContacts = contacts) {
    contactsList.innerHTML = '';
    
    if (filteredContacts.length === 0) {
        contactsList.innerHTML = '<p style="text-align: center; color: #999; padding: 20px;">暂无联系人</p>';
        return;
    }
    
    filteredContacts.forEach(contact => {
        const contactItem = document.createElement('div');
        contactItem.className = 'contact-item';
        
        // 创建联系人信息部分
        const contactInfo = document.createElement('div');
        contactInfo.className = 'contact-info';
        contactInfo.innerHTML = `
            <div class="contact-name">${contact.name}</div>
            <div class="contact-details">
                <div>电话: ${contact.phone}</div>
                ${contact.email ? `<div>邮箱: ${contact.email}</div>` : ''}
                ${contact.address ? `<div>地址: ${contact.address}</div>` : ''}
            </div>
        `;
        
        // 创建操作按钮部分
        const contactActions = document.createElement('div');
        contactActions.className = 'contact-actions';
        
        // 创建编辑按钮并直接绑定事件
        const editBtn = document.createElement('button');
        editBtn.className = 'edit-btn';
        editBtn.textContent = '编辑';
        editBtn.onclick = function() {
            handleEdit(contact.id);
        };
        
        // 创建删除按钮并直接绑定事件
        const deleteBtn = document.createElement('button');
        deleteBtn.className = 'delete-btn';
        deleteBtn.textContent = '删除';
        deleteBtn.onclick = function() {
            handleDelete(contact.id);
        };
        
        // 组装DOM结构
        contactActions.appendChild(editBtn);
        contactActions.appendChild(deleteBtn);
        contactItem.appendChild(contactInfo);
        contactItem.appendChild(contactActions);
        
        contactsList.appendChild(contactItem);
    });
}

// 处理保存
async function handleSave() {
    const name = nameInput.value.trim();
    const phone = phoneInput.value.trim();
    const email = emailInput.value.trim();
    const address = addressInput.value.trim();
    
    if (!name || !phone) {
        alert('姓名和电话号码不能为空');
        return;
    }
    
    const contactData = { name, phone, email, address };
    
    try {
        if (editingId) {
            // 更新联系人
            await updateContact(editingId, contactData);
        } else {
            // 添加联系人
            await addContact(contactData);
        }
        
        // 重置表单
        resetForm();
        
        // 重新加载联系人列表
        await loadContacts();
    } catch (error) {
        console.error('保存失败:', error);
        alert('保存失败，请重试');
    }
}

// 添加联系人
async function addContact(contactData) {
    if (USE_MOCK_DATA) {
        // 使用模拟数据
        const newContact = {
            id: Date.now(),
            ...contactData,
            created_at: new Date().toISOString(),
            updated_at: new Date().toISOString()
        };
        contacts.push(newContact);
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/contacts`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(contactData)
        });
        
        if (response.ok) {
            const newContact = await response.json();
            contacts.push(newContact);
        } else {
            // 使用模拟数据
            const newContact = {
                id: Date.now(),
                ...contactData
            };
            contacts.push(newContact);
        }
    } catch (error) {
        // 使用模拟数据
        const newContact = {
            id: Date.now(),
            ...contactData
        };
        contacts.push(newContact);
    }
}

// 更新联系人
async function updateContact(id, contactData) {
    if (USE_MOCK_DATA) {
        // 更新模拟数据
        const index = contacts.findIndex(c => c.id === id);
        if (index !== -1) {
            contacts[index] = { 
                ...contacts[index], 
                ...contactData,
                updated_at: new Date().toISOString()
            };
        }
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/contacts/${id}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(contactData)
        });
        
        if (response.ok) {
            const updatedContact = await response.json();
            const index = contacts.findIndex(c => c.id === id);
            if (index !== -1) {
                contacts[index] = updatedContact;
            }
        } else {
            // 更新模拟数据
            const index = contacts.findIndex(c => c.id === id);
            if (index !== -1) {
                contacts[index] = { ...contacts[index], ...contactData };
            }
        }
    } catch (error) {
        // 更新模拟数据
        const index = contacts.findIndex(c => c.id === id);
        if (index !== -1) {
            contacts[index] = { ...contacts[index], ...contactData };
        }
    }
}

// 删除联系人
async function handleDelete(id) {
    if (!confirm('确定要删除这个联系人吗？')) {
        return;
    }
    
    try {
        await deleteContact(id);
        await loadContacts();
    } catch (error) {
        console.error('删除失败:', error);
        alert('删除失败，请重试');
    }
}

async function deleteContact(id) {
    if (USE_MOCK_DATA) {
        // 删除模拟数据
        contacts = contacts.filter(c => c.id !== id);
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/contacts/${id}`, {
            method: 'DELETE'
        });
        
        if (response.ok) {
            contacts = contacts.filter(c => c.id !== id);
        } else {
            // 删除模拟数据
            contacts = contacts.filter(c => c.id !== id);
        }
    } catch (error) {
        // 删除模拟数据
        contacts = contacts.filter(c => c.id !== id);
    }
}

// 编辑联系人
function handleEdit(id) {
    const contact = contacts.find(c => c.id === id);
    if (contact) {
        editingId = id;
        formTitle.textContent = '编辑联系人';
        contactId.value = id;
        nameInput.value = contact.name;
        phoneInput.value = contact.phone;
        emailInput.value = contact.email || '';
        addressInput.value = contact.address || '';
    }
}

// 取消操作
function handleCancel() {
    resetForm();
}

// 重置表单
function resetForm() {
    editingId = null;
    formTitle.textContent = '添加联系人';
    contactId.value = '';
    nameInput.value = '';
    phoneInput.value = '';
    emailInput.value = '';
    addressInput.value = '';
}

// 搜索联系人
function handleSearch() {
    const searchTerm = searchInput.value.toLowerCase().trim();
    const filtered = contacts.filter(contact => 
        contact.name.toLowerCase().includes(searchTerm) ||
        contact.phone.includes(searchTerm) ||
        (contact.email && contact.email.toLowerCase().includes(searchTerm)) ||
        (contact.address && contact.address.toLowerCase().includes(searchTerm))
    );
    renderContactsList(filtered);
}

// 启动应用
init();