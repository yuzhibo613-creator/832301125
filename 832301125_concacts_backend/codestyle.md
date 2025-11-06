# 后端代码规范

## 规范来源
本代码规范基于以下标准制定：
- [PEP 8 - Python代码风格指南](https://pep8.org/)
- [Flask项目最佳实践](https://flask.palletsprojects.com/en/latest/styleguide/)

## Python 规范

### 命名规范
- 模块名：使用小写字母，单词间用下划线连接：`contact_service.py`
- 函数名：使用小写字母，单词间用下划线连接：`get_all_contacts()`
- 类名：使用大驼峰命名法：`ContactModel`
- 变量名：使用小写字母，单词间用下划线连接：`contact_id`, `user_name`
- 常量名：使用全大写字母，单词间用下划线连接：`API_PREFIX`, `MAX_PAGE_SIZE`
- 私有方法/属性：以单下划线开头：`_create_table()`

### 代码格式
- 使用4个空格进行缩进（不要使用Tab）
- 每行不超过79个字符
- 空行规范：
  - 类定义之间空2行
  - 函数定义之间空2行
  - 函数内部逻辑块之间空1行
- 导入语句分组，每组之间空1行：
  ```python
  # 标准库导入
  import os
  import sqlite3
  from datetime import datetime
  
  # 第三方库导入
  from flask import Blueprint, request, jsonify
  
  # 本地模块导入
  from ..service.contact_service import ContactService
  ```

### 字符串
- 单行字符串使用单引号：`name = 'John'`
- 多行字符串使用三单引号：`'''这是一个多行字符串'''`
- 避免在字符串中使用反斜杠进行行连接

### 注释规范
- 模块级注释：模块开头说明模块功能
- 类注释：类定义后使用文档字符串说明类的功能
- 函数注释：使用文档字符串说明函数功能、参数、返回值
  ```python
  def get_contact_by_id(contact_id):
      """
      根据ID获取联系人
      
      Args:
          contact_id (int): 联系人ID
          
      Returns:
          dict: 联系人信息
          
      Raises:
          ValueError: 当联系人不存在时抛出
      """
  ```

## Flask 规范

### 项目结构
- 使用蓝图（Blueprint）组织路由
- 遵循MVC架构：
  - model：数据模型层
  - service：业务逻辑层
  - controller：控制器层（路由）
  - config：配置文件

### 路由规范
- 使用RESTful API设计规范
- 路由URL使用小写，单词间用短横线连接
- HTTP方法使用正确的语义：
  - GET：获取资源
  - POST：创建资源
  - PUT：更新资源
  - DELETE：删除资源

### 响应格式
- 成功响应：
  - GET：返回资源数据（数组或对象）
  - POST：返回创建的资源数据，状态码201
  - PUT：返回更新后的资源数据
  - DELETE：返回成功消息
- 错误响应：
  - 统一格式：`{"error": "错误信息"}`
  - 使用合适的HTTP状态码

### 错误处理
- 捕获并处理可能的异常
- 提供有意义的错误信息
- 区分客户端错误和服务器错误

## 数据库规范

### SQLite操作
- 使用上下文管理器（with语句）管理数据库连接
- 避免SQL注入，使用参数化查询
- 适当使用事务确保数据一致性

### 数据验证
- 在service层进行数据验证
- 验证必填字段、数据格式、唯一性约束
- 提供明确的验证错误信息

## 通用规范

### 安全性
- 避免暴露敏感信息
- 验证用户输入
- 使用HTTPS（生产环境）

### 性能优化
- 避免不必要的数据库查询
- 合理使用缓存
- 优化大型结果集的处理

### 代码质量
- 遵循单一职责原则
- 避免重复代码
- 编写可测试的代码

### 文档
- 完善的API文档
- 清晰的README文件
- 必要的代码注释