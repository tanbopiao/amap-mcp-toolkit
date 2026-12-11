#!/usr/bin/env python3
"""城市速览 —— 空间智能 MCP 工具箱演示客户端。

输入一个地名，经 MCP 工具箱（象胥桥接高德开放平台 Web 服务 API）
生成该地点的空间情报简报：坐标、行政区划、实况天气、周边配套、可达性。

用法：
  AMAP_KEY=你的Key python3 demo_city_brief.py "广东省深圳市南山区科技园"

零第三方依赖，仅用 Python 标准库。
"""
import json
import os
import subprocess
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = os.path.join(HERE, "amap_openapi.json")
BASE_URL = "https://restapi.amap.com"


class McpClient:
    """与象胥 MCP server（stdio）对话的最小客户端。"""

    def __init__(self):
        self.proc = subprocess.Popen(
            ["python3", os.path.join(HERE, "xiangxu.py"),
             "--spec", SPEC, "--base-url", BASE_URL],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL, text=True)
        self._id = 0
        self._rpc("initialize", {"protocolVersion": "2024-11-05",
                                 "capabilities": {},
                                 "clientInfo": {"name": "city-brief", "version": "1.0"}})
        self._notify("notifications/initialized")

    def _send(self, obj):
        self.proc.stdin.write(json.dumps(obj) + "\n")
        self.proc.stdin.flush()

    def _recv(self, want_id):
        while True:
            line = self.proc.stdout.readline()
            if not line:
                raise RuntimeError("MCP server 无响应")
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            if d.get("id") == want_id:
                return d

    def _rpc(self, method, params):
        self._id += 1
        self._send({"jsonrpc": "2.0", "id": self._id, "method": method, "params": params})
        return self._recv(self._id)

    def _notify(self, method):
        self._send({"jsonrpc": "2.0", "method": method})

    def call(self, tool, **args):
        d = self._rpc("tools/call", {"name": tool, "arguments": args})
        payload = json.loads(d["result"]["content"][0]["text"])
        body = payload.get("body", payload)
        if str(body.get("status")) == "1":
            return body
        raise RuntimeError(f"高德接口返回异常：{body.get('info')}（infocode {body.get('infocode')}）")

    def close(self):
        try:
            self.proc.stdin.close()
            self.proc.wait(timeout=5)
        except Exception:
            self.proc.kill()


def brief(address, key):
    c = McpClient()
    try:
        geo = c.call("amap_geocode", key=key, address=address)
        hit = geo["geocodes"][0]
        loc = hit["location"]
        district = "".join(hit.get("district", ""))
        city = "".join(hit.get("city", "")) or district
        adcode = hit.get("adcode", "")

        weather = c.call("amap_weather", key=key, city=adcode, extensions="base")
        w = (weather.get("lives") or [{}])[0]

        lines = [f"# 空间情报简报：{address}", ""]
        lines.append(f"- **坐标**：{loc}（{hit.get('province','')}{city}{district}）")
        if w:
            lines.append(f"- **实况天气**：{w.get('weather','—')}，{w.get('temperature','—')}℃"
                         f"（{w.get('winddirection','—')}风 {w.get('windpower','—')}级，"
                         f"湿度 {w.get('humidity','—')}%，报告时间 {w.get('reporttime','—')}）")

        for label, kw in (("通勤地铁", "地铁站"), ("日常采买", "超市"), ("咖啡轻食", "咖啡馆")):
            around = c.call("amap_place_around", key=key, location=loc,
                            keywords=kw, radius=1500, offset=3)
            pois = around.get("pois", [])[:3]
            if pois:
                items = "；".join(f"{p['name']}（{p.get('distance','?')}米）" for p in pois)
                lines.append(f"- **{label}**：{items}")
            else:
                lines.append(f"- **{label}**：1500 米内暂无记录")

        lines.append("")
        lines.append("> 数据来源：高德开放平台 Web 服务 API，经空间智能 MCP 工具箱（象胥桥）调用。")
        return "\n".join(lines)
    finally:
        c.close()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    key = os.environ.get("AMAP_KEY", "")
    if not key:
        print("请先设置 AMAP_KEY 环境变量（高德开放平台 Web 服务类型 Key）")
        sys.exit(1)
    print(brief(sys.argv[1], key))
