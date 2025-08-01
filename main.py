import asyncio
import json
from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
import logging

# 配置日志记录，避免使用print输出到stdout
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# 初始化MCP服务器
mcp = FastMCP("weather-server")

# 美国国家气象局API基础URL
NWS_API_BASE = "https://api.weather.gov"

async def make_nws_request(url: str) -> dict[str, Any] | None:
    """发送HTTP请求到NWS API
    
    Args:
        url: 要请求的API URL
        
    Returns:
        API响应的JSON数据，如果请求失败则返回None
    """
    headers = {
        "User-Agent": "MCP Weather Server/1.0",
        "Accept": "application/geo+json"
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except httpx.TimeoutException:
            logger.error(f"请求超时: {url}")
            return None
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP错误 {e.response.status_code}: {url}")
            return None
        except Exception as e:
            logger.error(f"请求失败 {url}: {e}")
            return None

@mcp.tool()
async def get_alerts(state: str) -> str:
    """获取美国某州的天气警报
    
    Args:
        state: 两字母州代码（如 CA, NY, TX, FL等）
        
    Returns:
        格式化的天气警报信息字符串
    """
    # 验证州代码格式
    if not state or len(state) != 2:
        return "错误：请提供有效的两字母州代码（如 CA, NY, TX）"
    
    state = state.upper()
    url = f"{NWS_API_BASE}/alerts/active/area/{state}"
    logger.info(f"获取{state}州的天气警报")
    
    data = await make_nws_request(url)
    
    if not data or "features" not in data:
        return f"无法获取{state}州的警报数据，请检查网络连接或稍后重试"
    
    if not data["features"]:
        return f"{state}州当前没有活跃的天气警报"
    
    # 格式化警报信息
    alerts = []
    for feature in data["features"]:
        properties = feature["properties"]
        alert_info = f"""
🚨 警报: {properties.get("headline", "未知警报")}
📊 严重程度: {properties.get("severity", "未知")}
⏰ 生效时间: {properties.get("effective", "未知")}
⏳ 到期时间: {properties.get("expires", "未知")}
📝 描述: {properties.get("description", "无描述")[:300]}{'...' if len(properties.get("description", "")) > 300 else ""}
        """
        alerts.append(alert_info.strip())
    
    result = f"\n{state}州共有 {len(alerts)} 个活跃警报:\n\n" + "\n" + "="*50 + "\n".join(alerts)
    return result

@mcp.tool()
async def get_forecast(latitude: float, longitude: float) -> str:
    """获取指定位置的天气预报
    
    Args:
        latitude: 纬度（-90到90之间）
        longitude: 经度（-180到180之间）
        
    Returns:
        格式化的天气预报信息字符串
    """
    # 验证经纬度范围
    if not (-90 <= latitude <= 90):
        return "错误：纬度必须在-90到90之间"
    if not (-180 <= longitude <= 180):
        return "错误：经度必须在-180到180之间"
    
    logger.info(f"获取位置({latitude}, {longitude})的天气预报")
    
    # 首先获取预报网格端点
    points_url = f"{NWS_API_BASE}/points/{latitude},{longitude}"
    points_data = await make_nws_request(points_url)
    
    if not points_data:
        return "无法获取该位置的预报数据，请确认位置在美国境内"
    
    try:
        # 从响应中获取预报URL
        forecast_url = points_data["properties"]["forecast"]
        forecast_data = await make_nws_request(forecast_url)
        
        if not forecast_data:
            return "无法获取预报详情，请稍后重试"
        
        # 获取位置信息
        location_info = points_data["properties"]
        city = location_info.get("relativeLocation", {}).get("properties", {}).get("city", "未知城市")
        state = location_info.get("relativeLocation", {}).get("properties", {}).get("state", "未知州")
        
        # 格式化预报信息
        periods = forecast_data["properties"]["periods"][:5]  # 获取前5个时段
        forecasts = []
        
        for period in periods:
            forecast_info = f"""
📅 {period["name"]}:
🌡️ 温度: {period["temperature"]}°{period["temperatureUnit"]}
🌤️ 天气: {period["shortForecast"]}
💨 风向风速: {period.get("windDirection", "未知")} {period.get("windSpeed", "未知")}
📖 详情: {period["detailedForecast"]}
            """
            forecasts.append(forecast_info.strip())
        
        result = f"\n📍 {city}, {state} ({latitude}, {longitude}) 天气预报:\n\n" + "\n" + "="*50 + "\n".join(forecasts)
        return result
        
    except KeyError as e:
        logger.error(f"解析预报数据时出错: {e}")
        return "预报数据格式异常，无法解析"
    except Exception as e:
        logger.error(f"获取预报时发生未知错误: {e}")
        return "获取预报时发生未知错误，请稍后重试"

async def main():
    """运行MCP服务器
    
    这是MCP服务器的主入口点，使用stdio协议与客户端通信
    """
    logger.info("启动MCP天气服务器...")
    
    try:
        # FastMCP使用run_stdio方法来运行stdio服务器
        await mcp.run_stdio()
    except Exception as e:
        logger.error(f"服务器运行时出错: {e}")
        raise

if __name__ == "__main__":
    asyncio.run(main())
