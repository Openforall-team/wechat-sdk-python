from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="openforall-sdk",
    version="1.0.0",
    author="OpenForAll Team",
    author_email="support@openforall.com",
    description="企业级微信API开发工具包 - Python版 | Enterprise WeChat API Development Kit for Python",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Openforall-team/wechat-sdk-python",
    project_urls={
        "Bug Tracker": "https://github.com/Openforall-team/wechat-sdk-python/issues",
        "Documentation": "https://openforall.liebianjun.com/docs",
        "Source Code": "https://github.com/Openforall-team/wechat-sdk-python",
        "Homepage": "https://openforall.liebianjun.com",
    },
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.6",
    install_requires=[
        "requests>=2.20.0",
        "aiohttp>=3.7.0",
    ],
    keywords="wechat wechat-sdk wechat-pay payment oauth alipay sms openforall",
)
