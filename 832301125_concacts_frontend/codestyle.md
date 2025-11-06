# 前端代码规范

## 规范来源
本代码规范基于以下标准制定：
- [Airbnb JavaScript 风格指南](https://github.com/airbnb/javascript)
- [Google HTML/CSS 风格指南](https://google.github.io/styleguide/htmlcssguide.html)

## JavaScript 规范

### 命名规范
- 变量和函数使用小驼峰命名法：`userName`、`getContactById`
- 常量使用全大写加下划线：`API_BASE_URL`
- 类名使用大驼峰命名法：`ContactManager`
- DOM元素引用前缀：`elementName`

### 代码格式
- 使用2个空格进行缩进
- 每行最多80个字符
- 语句末尾必须加分号
- 使用单引号表示字符串
- 花括号风格：
  ```javascript
  if (condition) {
    // code
  }
  ```

### 变量声明
- 使用`const`声明不变的变量
- 使用`let`声明可变的变量
- 避免使用`var`

### 注释规范
- 单行注释：`// 这是单行注释`
- 函数注释：
  ```javascript
  /**
   * 获取所有联系人
   * @returns {Array} 联系人列表
   */
  function getAllContacts() {
    // code
  }
  ```

## HTML 规范

### 标签规范
- 使用小写标签名
- 所有标签必须闭合
- 属性值使用双引号

### 结构规范
- 使用语义化标签：`<header>`, `<nav>`, `<main>`, `<section>`, `<footer>`
- 为重要元素添加ID，为相关元素添加class
- ID使用小驼峰命名法
- class使用短横线命名法：`contact-item`, `form-group`

### 元数据
- 必须包含`<meta charset="UTF-8">`
- 必须包含`<meta name="viewport" content="width=device-width, initial-scale=1.0">`
- 页面必须有`<title>`标签

## CSS 规范

### 命名规范
- 选择器使用短横线命名法：`.contact-list`, `.btn-primary`
- ID选择器使用小驼峰命名法：`#contactForm`
- 颜色变量使用语义化命名：`--primary-color`, `--error-color`

### 代码格式
- 每个选择器占一行
- 属性名后加空格：`color: #333;`
- 每个属性占一行
- 花括号风格：
  ```css
  .container {
    margin: 0 auto;
    padding: 20px;
  }
  ```

### 样式优先级
- 避免使用`!important`
- 使用BEM命名约定避免样式冲突

## 通用规范

### 文件命名
- 文件名使用小写，单词间用短横线连接：`contacts-list.js`, `styles.css`

### 代码质量
- 避免在循环中修改DOM
- 使用事件委托处理大量元素
- 避免使用全局变量
- 错误处理必须完善

### 性能优化
- 减少DOM操作
- 合理使用缓存
- 避免不必要的HTTP请求
- 图片使用合适的格式和大小