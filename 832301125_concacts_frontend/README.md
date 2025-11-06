# 通讯录系统前端

## 项目简介
这是一个前后端分离的通讯录管理系统的前端部分，使用原生JavaScript、HTML和CSS实现。支持联系人的添加、修改、删除和搜索功能。

## 项目结构
```
|-学号_concacts_frontend/
   |- index.html         # 主页面
   |- src/
      |- contacts.js     # 主要的JavaScript逻辑
      |- styles.css      # 样式文件
   |- README.md          # 项目说明
   |- codestyle.md       # 代码规范
```

## 功能特性
- **添加联系人**：支持添加姓名、电话号码、邮箱和地址
- **修改联系人**：编辑现有联系人的信息
- **删除联系人**：删除不需要的联系人
- **搜索联系人**：根据姓名、电话、邮箱或地址搜索联系人
- **响应式设计**：适配不同屏幕尺寸

## 使用方法
1. 直接在浏览器中打开 `index.html` 文件
2. 系统会自动加载模拟数据（如果后端API不可用）
3. 正常使用需要启动后端服务

## API接口
前端会向后端发送以下请求：
- `GET /api/contacts` - 获取所有联系人
- `GET /api/contacts/{id}` - 获取单个联系人
- `POST /api/contacts` - 添加新联系人
- `PUT /api/contacts/{id}` - 更新联系人信息
- `DELETE /api/contacts/{id}` - 删除联系人
- `GET /api/contacts?q={query}` - 搜索联系人

## 技术栈
- HTML5
- CSS3
- JavaScript (ES6+)

## 开发说明
- 前端使用原生JavaScript实现，无需构建工具
- 支持离线使用（使用模拟数据）
- 响应式设计，适配移动端和桌面端