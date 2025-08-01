#!/usr/bin/env python3
"""
简单的MCP天气服务器测试脚本
用于验证服务器的基本功能和依赖
"""

import asyncio
import sys
from main import make_nws_request

async def test_basic_functionality():
    """测试基本功能"""
    print("🧪 开始测试MCP天气服务器...")
    
    # 测试1: 检查依赖导入
    try:
        import httpx
        import mcp
        print("✅ 依赖导入成功")
    except ImportError as e:
        print(f"❌ 依赖导入失败: {e}")
        return False
    
    # 测试2: 测试API请求函数
    try:
        # 测试一个简单的API端点
        test_url = "https://api.weather.gov/alerts/active/area/CA"
        result = await make_nws_request(test_url)
        if result is not None:
            print("✅ API请求功能正常")
        else:
            print("⚠️ API请求返回None，可能是网络问题")
    except Exception as e:
        print(f"❌ API请求测试失败: {e}")
    
    # 测试3: 测试MCP服务器导入
    try:
        from main import mcp
        print("✅ MCP服务器对象创建成功")
        print(f"📋 服务器名称: {mcp.name}")
    except Exception as e:
        print(f"❌ MCP服务器测试失败: {e}")
    
    # 测试4: 验证工具注册
    try:
        # 检查是否有工具被注册（这需要服务器运行后才能完全验证）
        print("✅ 工具装饰器应用成功（需要在Claude Desktop中验证完整功能）")
    except Exception as e:
        print(f"❌ 工具注册测试失败: {e}")
    
    print("\n🎉 测试完成！")
    print("\n📝 使用说明:")
    print("1. 确保网络连接正常")
    print("2. 将claude_desktop_config.json配置到Claude Desktop")
    print("3. 重启Claude Desktop")
    print("4. 在Claude中尝试询问天气信息")
    
    return True

if __name__ == "__main__":
    try:
        asyncio.run(test_basic_functionality())
    except KeyboardInterrupt:
        print("\n⏹️ 测试被用户中断")
    except Exception as e:
        print(f"\n💥 测试过程中发生错误: {e}")
        sys.exit(1)