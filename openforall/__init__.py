"""
OpenForAll WeChat SDK for Python
企业级微信API开发工具包

Author: OpenForAll Team
Email: support@openforall.com
Homepage: https://openforall.liebianjun.com
"""

__version__ = "1.0.0"
__author__ = "OpenForAll Team"
__email__ = "support@openforall.com"

from .client import OpenForAllClient, AsyncOpenForAllClient

__all__ = ['OpenForAllClient', 'AsyncOpenForAllClient']
