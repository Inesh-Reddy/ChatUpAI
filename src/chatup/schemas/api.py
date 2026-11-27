from typing import Any, Literal

from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    user_id: str = Field(default="", description="Temporary user identifier")
    display_name: str = Field(default="", description="Name shown for the user")


class UserResponse(BaseModel):
    user_id: str = Field(default="", description="Temporary user identifier")
    display_name: str = Field(default="", description="Name shown for the user")


class ThreadCreate(BaseModel):
    title: str = Field(default="", description="Title of the chat thread")


class ThreadUpdate(BaseModel):
    title: str = Field(default="", description="Updated title of the chat thread")


class ThreadResponse(BaseModel):
    thread_id: str = Field(default="", description="Unique identifier for the chat thread")
    title: str = Field(default="", description="Title of the chat thread")
    created_at: str | None = Field(default="", description="Thread creation timestamp")
    updated_at: str | None = Field(default="", description="Thread last-updated timestamp")


class ChatRequest(BaseModel):
    message: str = Field(default="", description="Message sent by the user")


class ChatResponse(BaseModel):
    reply: str = Field(default="", description="Assistant reply")
    thread_id: str = Field(default="", description="Unique identifier for the chat thread")


class MessageItem(BaseModel):
    role: Literal["user", "assistant"] = Field(
        default="user", description="Role that sent the message"
    )
    content: str = Field(default="", description="Message content")


class Messageresponse(BaseModel):
    reply: str = Field(default="", description="Assistant reply")
    thread_id: str = Field(default="", description="Unique identifier for the chat thread")


class MemoryListResponse(BaseModel):
    semantic: list[dict[str, Any]] = Field(
        default_factory=list, description="Semantic memories and their associated files"
    )
    episodes: list[dict[str, Any]] = Field(
        default_factory=list, description="Episodic memories"
    )
    profile: list[dict[str, Any]] = Field(
        default_factory=list, description="User profile memories"
    )
    prcedural: list[dict[str, Any]] = Field(
        default_factory=list, description="Procedural memories"
    )
