# OpenForAll 微信开发 SDK - Python版

<div align="center">

![OpenForAll Logo](https://img.shields.io/badge/OpenForAll-微信开发SDK-blue)
[![Python Version](https://img.shields.io/badge/Python-%3E%3D3.6-3776AB.svg)](https://www.python.org/)
[![PyPI version](https://img.shields.io/pypi/v/openforall-sdk.svg)](https://pypi.org/project/openforall-sdk/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Downloads](https://img.shields.io/pypi/dm/openforall-sdk.svg)](https://pypi.org/project/openforall-sdk/)

**🚀 企业级微信API开发工具包 | 5分钟快速接入 | Pythonic设计**

[快速开始](#快速开始) • [在线演示](https://openforall.liebianjun.com/sdk/python/demo/) • [完整文档](https://openforall.liebianjun.com/docs) • [API参考](#api文档)

</div>

---

## ✨ 核心特性

### 🎯 功能全面
- ✅ **微信支付** - 扫码支付、公众号支付、APP支付、H5支付
- ✅ **微信授权** - OAuth2.0授权登录、用户信息获取
- ✅ **微信红包** - 现金红包、裂变红包、企业付款
- ✅ **用户管理** - 注册、登录、资料管理、权限控制
- ✅ **支付宝支付** - PC支付、手机支付、扫码支付
- ✅ **短信验证** - 阿里云、腾讯云短信接口
- ✅ **邮件服务** - 验证码、通知邮件
- ✅ **文件上传** - 图片、文档、视频上传

### 🐍 Pythonic设计
- 🎨 **优雅API** - 符合Python编程习惯
- 🔄 **异步支持** - 支持asyncio异步编程
- 📦 **类型提示** - 完整的类型注解
- 🧪 **测试覆盖** - 完善的单元测试

### 🔒 安全可靠
- 🛡️ **金融级安全** - 签名验证、加密传输、防重放攻击
- 🔐 **权限控制** - 基于角色的访问控制(RBAC)
- 📝 **完整日志** - 操作日志、错误日志、审计日志
- ⚡ **高性能** - 连接池、缓存优化、异步处理

---

## 📋 目录

- [系统要求](#系统要求)
- [快速开始](#快速开始)
- [安装方式](#安装方式)
- [配置说明](#配置说明)
- [使用示例](#使用示例)
- [异步编程](#异步编程)
- [API文档](#api文档)
- [常见问题](#常见问题)
- [贡献指南](#贡献指南)
- [技术支持](#技术支持)

---

## 🔧 系统要求

- **Python** >= 3.6
- **requests** >= 2.20.0
- **aiohttp** >= 3.7.0 (异步支持)

---

## 🚀 快速开始

### 安装

```bash
pip install openforall-sdk
```

### 基础使用

```python
from openforall import OpenForAllClient

# 1. 配置初始化
config = {
    'api_key': 'your_api_key',
    'api_secret': 'your_api_secret',
    'api_url': 'https://openforall.liebianjun.com'
}

# 2. 创建客户端
client = OpenForAllClient(config)

# 3. 用户登录
result = client.user_login('username', 'password')

if result:
    print(f"登录成功！Token: {result['data']['token']}")
else:
    print(f"登录失败: {client.last_error}")
```

---

## 📦 安装方式

### PyPI安装（推荐）

```bash
pip install openforall-sdk
```

### 从源码安装

```bash
git clone https://github.com/openforall/wechat-sdk-python.git
cd wechat-sdk-python
pip install -e .
```

### 使用虚拟环境

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 安装SDK
pip install openforall-sdk
```

---

## ⚙️ 配置说明

### 基础配置

```python
config = {
    # API密钥（必填）
    'api_key': 'your_api_key_here',
    
    # API密钥（必填）
    'api_secret': 'your_api_secret_here',
    
    # API地址（必填）
    'api_url': 'https://your-domain.com',
    
    # 调试模式（可选）
    'debug': False,
    
    # 超时时间（可选，秒）
    'timeout': 30,
    
    # 日志路径（可选）
    'log_path': '/path/to/logs',
}

client = OpenForAllClient(config)
```

### 环境变量配置（推荐）

```python
import os

config = {
    'api_key': os.getenv('OPENFORALL_API_KEY'),
    'api_secret': os.getenv('OPENFORALL_API_SECRET'),
    'api_url': os.getenv('OPENFORALL_API_URL'),
}
```

---

## 💡 使用示例

### 用户注册与登录

```python
from openforall import OpenForAllClient

client = OpenForAllClient(config)

# 1. 发送短信验证码
result = client.send_sms('13800138000', 'register')

# 2. 用户注册
result = client.user_register(
    username='testuser',
    password='password123',
    email='test@example.com',
    mobile='13800138000',
    code='123456'
)

# 3. 用户登录
result = client.user_login('testuser', 'password123')

if result:
    token = result['data']['token']
    user_info = result['data']['userinfo']
    print(f"登录成功！用户ID: {user_info['id']}")

# 4. 手机验证码登录
result = client.user_mobile_login('13800138000', '123456')
```

### 微信支付

```python
# 1. 创建支付订单
result = client.create_payment({
    'type': 'package',
    'payment_method': 'wechat',
    'package_id': 1,
    'order_no': f'ORD{int(time.time())}',
    'amount': 99.00
})

if result:
    bill_id = result['data']['bill_id']
    
    # 2. 发起微信扫码支付
    pay_result = client.wechat_pay(bill_id, 'NATIVE')
    
    if pay_result:
        qrcode_url = pay_result['data']['code_url']
        print(f"请扫码支付: {qrcode_url}")

# 3. 查询支付状态
result = client.query_payment('ORD1234567890')

if result and result['data']['status'] == 'paid':
    print("支付成功！")
```

### 支付宝支付

```python
# 1. 创建支付订单
result = client.create_payment({
    'type': 'package',
    'payment_method': 'alipay',
    'package_id': 1,
    'order_no': f'ORD{int(time.time())}',
    'amount': 99.00
})

# 2. 发起支付宝支付
pay_result = client.alipay(result['data']['bill_id'])

if pay_result:
    # 跳转到支付宝支付页面
    pay_url = pay_result['data']['pay_url']
    print(f"支付链接: {pay_url}")
```

### 用户信息管理

```python
# 获取用户信息
result = client.get_user_info()

if result:
    user_info = result['data']
    print(f"用户名: {user_info['username']}")
    print(f"余额: {user_info['money']}")

# 修改用户资料
result = client.update_profile({
    'nickname': '新昵称',
    'bio': '个人简介',
    'avatar': 'https://example.com/avatar.jpg'
})

# 修改邮箱
result = client.change_email('newemail@example.com', '123456')

# 修改手机号
result = client.change_mobile('13900139000', '123456')

# 重置密码
result = client.reset_password('13800138000', '123456', 'newpassword')
```

### 文件上传

```python
# 上传图片
with open('/path/to/image.jpg', 'rb') as f:
    result = client.upload_file(f)
    
if result:
    image_url = result['data']['url']
    print(f"上传成功: {image_url}")

# 或者直接传入文件路径
result = client.upload_file('/path/to/image.jpg')
```

### 短信和邮件验证

```python
# 发送短信验证码
result = client.send_sms('13800138000', 'register')

# 验证短信验证码
result = client.verify_sms('13800138000', '123456', 'register')

# 发送邮件验证码
result = client.send_email('test@example.com', 'register')

# 验证邮件验证码
result = client.verify_email('test@example.com', '123456', 'register')
```

---

## 🔄 异步编程

SDK支持asyncio异步编程，适合高并发场景：

```python
import asyncio
from openforall import AsyncOpenForAllClient

async def main():
    # 创建异步客户端
    client = AsyncOpenForAllClient(config)
    
    # 异步用户登录
    result = await client.user_login('username', 'password')
    
    if result:
        print(f"登录成功！Token: {result['data']['token']}")
    
    # 异步创建支付订单
    result = await client.create_payment({
        'type': 'package',
        'payment_method': 'wechat',
        'package_id': 1,
        'order_no': f'ORD{int(time.time())}',
        'amount': 99.00
    })
    
    # 关闭客户端
    await client.close()

# 运行异步程序
asyncio.run(main())
```

### 并发请求

```python
import asyncio
from openforall import AsyncOpenForAllClient

async def main():
    client = AsyncOpenForAllClient(config)
    
    # 并发执行多个请求
    tasks = [
        client.get_user_info(),
        client.query_payment('ORD123'),
        client.query_payment('ORD456'),
    ]
    
    results = await asyncio.gather(*tasks)
    
    for result in results:
        print(result)
    
    await client.close()

asyncio.run(main())
```

---

## 📚 API文档

### 用户接口

| 方法 | 说明 | 参数 |
|------|------|------|
| `user_register()` | 用户注册 | username, password, email, mobile, code |
| `user_login()` | 账号登录 | account, password |
| `user_mobile_login()` | 手机验证码登录 | mobile, captcha |
| `get_user_info()` | 获取用户信息 | - |
| `update_profile()` | 修改用户资料 | data: dict |
| `change_email()` | 修改邮箱 | email, code |
| `change_mobile()` | 修改手机号 | mobile, code |
| `reset_password()` | 重置密码 | mobile, code, newpassword |
| `user_logout()` | 退出登录 | - |

### 支付接口

| 方法 | 说明 | 参数 |
|------|------|------|
| `create_payment()` | 创建支付订单 | data: dict |
| `wechat_pay()` | 微信支付 | bill_id, trade_type, openid |
| `alipay()` | 支付宝支付 | bill_id |
| `balance_pay()` | 余额支付 | bill_id, request_id |
| `balance_pay_package()` | 余额支付套餐 | data: dict |
| `query_payment()` | 查询支付状态 | order_no |
| `cancel_payment()` | 取消支付 | order_no |

### 短信和邮件接口

| 方法 | 说明 | 参数 |
|------|------|------|
| `send_sms()` | 发送短信验证码 | mobile, event |
| `verify_sms()` | 验证短信验证码 | mobile, code, event |
| `send_email()` | 发送邮件验证码 | email, event |
| `verify_email()` | 验证邮件验证码 | email, code, event |

### 公共接口

| 方法 | 说明 | 参数 |
|------|------|------|
| `init()` | 初始化配置 | version, lng, lat |
| `upload_file()` | 上传文件 | file |
| `get_captcha()` | 获取验证码 | id |

---

## 🔍 错误处理

### 基础错误处理

```python
result = client.user_login('username', 'password')

if result is None:
    error = client.last_error
    print(f"API错误: {error}")
else:
    data = result['data']
    print(f"登录成功: {data}")
```

### 异常处理

```python
from openforall.exceptions import (
    OpenForAllException,
    AuthenticationError,
    ValidationError,
    NetworkError
)

try:
    result = client.user_login('username', 'password')
except AuthenticationError as e:
    print(f"认证失败: {e}")
except ValidationError as e:
    print(f"参数验证失败: {e}")
except NetworkError as e:
    print(f"网络错误: {e}")
except OpenForAllException as e:
    print(f"SDK错误: {e}")
```

### 日志记录

```python
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# SDK会自动记录日志
client = OpenForAllClient(config)
result = client.user_login('username', 'password')
```

---

## ❓ 常见问题

### 1. 如何获取API密钥？

访问 [OpenForAll平台](https://openforall.liebianjun.com)，注册账号后在"应用管理"页面创建应用。

### 2. 如何处理中文编码问题？

SDK默认使用UTF-8编码，确保您的Python文件也使用UTF-8编码：

```python
# -*- coding: utf-8 -*-
```

### 3. 如何使用代理？

```python
config = {
    'api_key': 'your_api_key',
    'api_secret': 'your_api_secret',
    'api_url': 'https://openforall.liebianjun.com',
    'proxies': {
        'http': 'http://proxy.example.com:8080',
        'https': 'https://proxy.example.com:8080',
    }
}
```

### 4. 支持哪些Python版本？

SDK支持Python 3.6及以上版本，推荐使用Python 3.8或更高版本。

### 5. 如何在Django中使用？

```python
# settings.py
OPENFORALL_CONFIG = {
    'api_key': 'your_api_key',
    'api_secret': 'your_api_secret',
    'api_url': 'https://openforall.liebianjun.com',
}

# views.py
from django.conf import settings
from openforall import OpenForAllClient

def login_view(request):
    client = OpenForAllClient(settings.OPENFORALL_CONFIG)
    result = client.user_login(username, password)
    # ...
```

### 6. 如何在Flask中使用？

```python
from flask import Flask
from openforall import OpenForAllClient

app = Flask(__name__)

# 配置
app.config['OPENFORALL_CONFIG'] = {
    'api_key': 'your_api_key',
    'api_secret': 'your_api_secret',
    'api_url': 'https://openforall.liebianjun.com',
}

# 创建客户端
client = OpenForAllClient(app.config['OPENFORALL_CONFIG'])

@app.route('/login', methods=['POST'])
def login():
    result = client.user_login(username, password)
    # ...
```

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 如何贡献

1. **Fork** 本仓库
2. **创建** 特性分支 (`git checkout -b feature/AmazingFeature`)
3. **提交** 更改 (`git commit -m 'Add some AmazingFeature'`)
4. **推送** 到分支 (`git push origin feature/AmazingFeature`)
5. **提交** Pull Request

### 开发环境设置

```bash
# 克隆仓库
git clone https://github.com/openforall/wechat-sdk-python.git
cd wechat-sdk-python

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 代码格式化
black .
isort .

# 类型检查
mypy openforall
```

### 代码规范

- 遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/) 编码规范
- 使用类型注解
- 编写文档字符串
- 添加单元测试

---

## 📞 技术支持

### 获取帮助

- 📖 **文档中心**: https://openforall.liebianjun.com/docs
- 💬 **问题反馈**: [GitHub Issues](https://github.com/openforall/wechat-sdk-python/issues)
- 📧 **邮件支持**: support@openforall.com
- 💼 **商务合作**: business@openforall.com

### 社区交流

- 🐛 **Bug反馈**: [提交Issue](https://github.com/openforall/wechat-sdk-python/issues/new)
- 💡 **功能建议**: [功能请求](https://github.com/openforall/wechat-sdk-python/issues/new?labels=enhancement)
- 📚 **技术博客**: [CSDN](https://blog.csdn.net/openforall) | [掘金](https://juejin.cn/user/openforall)

---

## 🌟 相关项目

### 官方SDK

- 🐘 **PHP SDK**: [openforall/wechat-sdk-php](https://github.com/openforall/wechat-sdk-php)
- 📗 **Node.js SDK**: [openforall/wechat-sdk-nodejs](https://github.com/openforall/wechat-sdk-nodejs)
- ☕ **Java SDK**: [openforall/wechat-sdk-java](https://github.com/openforall/wechat-sdk-java)

### 框架集成

- 🎯 **Django**: [openforall/django-wechat](https://github.com/openforall/django-wechat)
- 🚀 **Flask**: [openforall/flask-wechat](https://github.com/openforall/flask-wechat)
- 🔥 **FastAPI**: [openforall/fastapi-wechat](https://github.com/openforall/fastapi-wechat)

---

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

---

## 📈 项目统计

![PyPI - Downloads](https://img.shields.io/pypi/dm/openforall-sdk)
![GitHub stars](https://img.shields.io/github/stars/openforall/wechat-sdk-python?style=social)
![GitHub forks](https://img.shields.io/github/forks/openforall/wechat-sdk-python?style=social)

---

<div align="center">

**⭐ 如果这个项目对您有帮助，请给我们一个Star！⭐**

Made with ❤️ by [OpenForAll Team](https://openforall.liebianjun.com)

[官网](https://openforall.liebianjun.com) • [文档](https://openforall.liebianjun.com/docs) • [PyPI](https://pypi.org/project/openforall-sdk/) • [博客](https://blog.openforall.com)

</div>
