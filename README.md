# MCP天气服务器

一个基于Model Context Protocol (MCP)的天气服务器，可以获取美国的天气警报和天气预报信息。

## 功能特性

- 🚨 **天气警报查询**: 获取美国任意州的活跃天气警报
- 🌤️ **天气预报查询**: 获取指定经纬度位置的详细天气预报
- 🔒 **参数验证**: 完善的输入参数验证和错误处理
- 📝 **详细日志**: 完整的日志记录和错误追踪
- 🌐 **免费API**: 使用美国国家气象局的免费公开API

## 快速开始

### 1. 环境要求
- Python 3.12+
- uv 包管理器
- Claude Desktop

### 2. 安装依赖
```bash
cd mcp-weather-server
uv sync
```

### 3. 测试服务器
```bash
uv run test_server.py
```

### 4. 配置Claude Desktop
1. 复制 `claude_desktop_config.json` 的内容
2. 粘贴到Claude Desktop配置文件中
3. 修改路径为你的实际项目路径
4. 重启Claude Desktop

## 使用示例

### 查询天气警报
```
查看加州的天气警报
获取纽约州的天气警告
德州有什么天气警报吗？
```

### 查询天气预报
```
获取纽约市的天气预报（纬度：40.7128，经度：-74.0060）
查看洛杉矶的天气（纬度：34.0522，经度：-118.2437）
```

## 项目结构

```
mcp-weather-server/
├── main.py                    # 主服务器代码
├── test_server.py             # 测试脚本
├── claude_desktop_config.json # Claude Desktop配置示例
├── USAGE.md                   # 详细使用说明
├── README.md                  # 项目说明
├── pyproject.toml             # 项目配置和依赖
└── create_mcp_server.md       # 开发教程文档
```

## 技术实现

- **MCP协议**: 使用FastMCP实现标准的MCP服务器
- **异步处理**: 使用asyncio和httpx进行异步HTTP请求
- **错误处理**: 完善的异常处理和用户友好的错误信息
- **日志记录**: 遵循MCP协议，避免stdout污染
- **参数验证**: 严格的输入参数验证

## API来源

使用美国国家气象局 (National Weather Service) 的公开API：
- 基础URL: https://api.weather.gov
- 无需API密钥
- 免费使用
- 仅支持美国境内位置

## 故障排除

详细的故障排除指南请参考 [USAGE.md](USAGE.md)

## 开发说明

本项目基于 [create_mcp_server.md](create_mcp_server.md) 教程开发，展示了如何从零开始构建一个完整的MCP服务器。

## 许可证

MIT License