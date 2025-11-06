# 通讯录系统后端

## 项目简介
这是一个前后端分离的通讯录管理系统的后端部分，使用Flask框架实现RESTful API。支持联系人的增删改查操作，并使用SQLite数据库存储数据。

## 项目结构
```
|-学号_concacts_backend/
   |- src/
      |- controller/     # 控制器层
         |- contacts.py  # 联系人相关API
      |- model/          # 数据模型层
         |- contacts.py  # 联系人数据模型
      |- service/        # 业务逻辑层
         |- contact_service.py  # 联系人服务
      |- config/         # 配置文件
         |- config.py    # 系统配置
      |- app.py          # Flask应用
      |- main.py         # 入口文件
   |- data/              # 数据目录（自动创建）
      |- contacts.db     # SQLite数据库文件（自动创建）
   |- requirements.txt   # 依赖列表
   |- README.md          # 项目说明
   |- codestyle.md       # 代码规范
```

## 功能特性
- **CRUD操作**：完整的联系人增删改查功能
- **数据验证**：电话号码格式验证、必填字段检查
- **错误处理**：统一的错误响应格式
- **CORS支持**：允许跨域请求
- **SQLite数据库**：轻量级数据库存储

## API接口
### 联系人管理
- `GET /api/contacts` - 获取所有联系人
- `GET /api/contacts/{id}` - 根据ID获取联系人
- `POST /api/contacts` - 创建新联系人
- `PUT /api/contacts/{id}` - 更新联系人信息
- `DELETE /api/contacts/{id}` - 删除联系人
- `GET /api/contacts?q={query}` - 搜索联系人

### 系统接口
- `GET /` - API根路径，返回接口说明
- `GET /health` - 健康检查

## 技术栈
- Python 3.8+
- Flask 2.3.3
- Flask-CORS
- SQLite

## 安装和运行
1. 安装依赖：
   ```
   pip install -r requirements.txt
   ```

2. 启动服务：
   ```
   python src/main.py
   ```

3. 服务将在 http://localhost:3000 启动

## 数据模型
联系人表（contacts）字段：
- `id` - 主键，自动增长
- `name` - 姓名（必填）
- `phone` - 电话号码（必填，唯一）
- `email` - 邮箱（可选）
- `address` - 地址（可选）
- `created_at` - 创建时间
- `updated_at` - 更新时间