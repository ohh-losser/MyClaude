from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, Discriminator


class PingCommand(BaseModel):
    """客户端发送的 ping 命令，守护进程收到后回 pong"""
    type: Literal["core.ping"] = "core.ping"
    client: str  # 客户端标识，如 "cat-tui" 或 "cat-cli"


class PongResult(BaseModel):
    """守护进程回给客户端的 pong 响应"""
    server_version: str
    uptime_ms: int
    received_at: str  # ISO 8601 时间戳


# 根据 type 字段决定命令类型的判别联合
Command = Annotated[
    PingCommand,
    Discriminator("type"),
]
