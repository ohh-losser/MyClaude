from __future__ import annotations

from typing import Annotated, Literal

from pydantic import BaseModel, Discriminator


class CoreStartedEvent(BaseModel):
    """守护进程启动时发出的事件"""
    type: Literal["core.started"] = "core.started"
    listen_addr: str  # e.g. "127.0.0.1:7437"
    version: str


# S0 占位：后续版本会添加更多事件类型
# RunStartedEvent, StepStartedEvent, ToolCallStartedEvent 等
Event = Annotated[
    CoreStartedEvent,
    Discriminator("type"),
]
