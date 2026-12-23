# EVIDENCE · 声称即对账

## 声称即对账表

| 产品声称 | 证据类型 | 如何复现 | 预期结果 |
| --- | --- | --- | --- |
| 2026 高德空间智能开发者大赛（探图者计划）参赛作品 · 形式 B：高德 AI 能力应用（MCP + 开放平台 API）。 | README 审读 | 阅读 README.md 开头定位节 | 定位与仓库内容一致 |
| 可经 `python3` 运行 | 命令实测 | `python3 xiangxu.py --spec amap_openapi.json --base-url https://restapi.amap.com` | 命令可跑通，输出与 README 一致 |

## 证据待补

本仓为存量仓，产品能力的逐项对账表待补；当前以 README 为权威说明，未在此编造数值。

## 一键复现

```bash
python3 xiangxu.py --spec amap_openapi.json --base-url https://restapi.amap.com

```

## 回链

维护者站点与成果总册：[huodouai.com](https://huodouai.com)
