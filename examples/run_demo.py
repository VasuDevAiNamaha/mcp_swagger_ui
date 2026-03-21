from __future__ import annotations

from contextlib import asynccontextmanager
from typing import Dict

from fastapi import FastAPI, Header, HTTPException
from mcp.server.fastmcp import FastMCP
import uvicorn

from mcp_swagger_ui import mount_mcp_docs

def build_demo_mcp() -> FastMCP:
    mcp = FastMCP(
        "Demo MCP Server",
        stateless_http=True,
        json_response=True,
        streamable_http_path="/",
    )

    @mcp.tool()
    def search_users(query: str, limit: int = 10) -> dict:
        """Search users by text query."""
        return {"items": [{"id": "u1", "query": query, "limit": limit}]}

    @mcp.tool()
    def get_weather(city: str) -> dict:
        """Return weather for a city."""
        return {"city": city, "temp_c": 24.5}

    @mcp.prompt()
    def summarize_text(text: str) -> str:
        """Prompt template for concise summaries."""
        return f"Summarize this text in 2 lines:\\n\\n{text}"

    @mcp.resource("users://profile/{id}")
    def user_profile(id: str) -> str:
        """User profile resource by id."""
        return f"{{\"id\": \"{id}\", \"name\": \"User {id}\"}}"

    return mcp


def docs_auth(x_api_key: str | None = Header(default=None)) -> None:
    # Optional docs protection for testing "behind auth" behavior.
    if x_api_key != "secret-docs-key":
        raise HTTPException(status_code=401, detail="Unauthorized docs access")


def build_app() -> FastAPI:
    mcp = build_demo_mcp()
    mcp_http_app = mcp.streamable_http_app()

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        async with mcp.session_manager.run():
            yield

    app = FastAPI(title="MCP Swagger UI Demo", lifespan=lifespan)
    app.mount("/mcp", mcp_http_app)

    mount_mcp_docs(
        app,
        mcp,
        mount_path="/mcp-docs",
        title="Demo MCP Docs",
        version="0.1.0",
        mcp_rpc_path="/mcp",
        auth_dependency=docs_auth,
    )

    @app.get("/health")
    async def health() -> Dict[str, str]:
        return {"status": "ok"}

    return app


app = build_app()


if __name__ == "__main__":
    uvicorn.run("run_demo:app", host="127.0.0.1", port=8080)
