# 空间智能 MCP 工具箱（Amap Spatial MCP Toolkit）

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
2026 高德空间智能开发者大赛（探图者计划）参赛作品 · 形式 B：高德 AI 能力应用（MCP + 开放平台 API）。

## 这是什么

把高德开放平台 Web 服务 API 一键封装成标准 MCP server，让任意支持 MCP 的智能体、
IDE 或客户端开箱即得 7 项空间能力；再配一个演示客户端「城市速览」，
输入地名即出空间情报简报（坐标、行政区划、实况天气、周边配套）。

- **桥接层**：`xiangxu.py` —— OpenAPI → MCP 桥（轻量复刻自 tadata-org/fastapi_mcp，MIT，独立重写无代码血缘，纯标准库零依赖）
- **规格层**：`amap_openapi.json` —— 高德 Web 服务 API v3 七个端点的 OpenAPI 规格
- **演示层**：`demo_city_brief.py` —— 「城市速览」演示客户端，经 MCP 协议调用工具箱

## 覆盖的高德能力（能力清单）

| MCP 工具 | 高德端点 | 能力 |
| --- | --- | --- |
| amap_geocode | /v3/geocode/geo | 地理编码 |
| amap_regeo | /v3/geocode/regeo | 逆地理编码 |
| amap_place_text | /v3/place/text | 关键字 POI 搜索 |
| amap_place_around | /v3/place/around | 周边 POI 搜索 |
| amap_weather | /v3/weather/weatherInfo | 天气查询（实况/预报） |
| amap_distance | /v3/distance | 距离测量 |
| amap_direction_driving | /v3/direction/driving | 驾车路径规划 |

## 快速开始

```bash
# 1. 在高德开放平台创建「Web 服务」类型 Key（免费）
# 2. 运行演示客户端
AMAP_KEY=你的Key python3 demo_city_brief.py "广东省深圳市南山区科技园"

# 3. 把工具箱接入任意 MCP 客户端（stdio）
python3 xiangxu.py --spec amap_openapi.json --base-url https://restapi.amap.com
```

## 致谢与出处

- 高德开放平台 Web 服务 API：能力来源，遵循其服务条款使用
- tadata-org/fastapi_mcp（MIT）：象胥 xiangxu 的轻量化复刻对象，独立重写、无代码血缘
- 本仓库代码以 MIT 许可证发布

## 符合性声明

见 `符合性声明-草稿.md`（官方模板发布后按模板重排）。


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is amap-mcp-toolkit?**
空间智能 MCP 工具箱（Amap Spatial MCP Toolkit） (amap-mcp-toolkit) — 2026 高德空间智能开发者大赛（探图者计划）参赛作品 · 形式 B：高德 AI 能力应用（MCP + 开放平台 API）。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python3 xiangxu.py --spec amap_openapi.json --base-url https://restapi.amap.com
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
