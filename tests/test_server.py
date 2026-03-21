from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from mcp.server.fastmcp import FastMCP

from mcp_swagger_ui.server import create_docs_router, mount_mcp_docs


def build_test_mcp() -> FastMCP:
    mcp = FastMCP(
        "Test MCP",
        stateless_http=True,
        json_response=True,
        streamable_http_path="/",
    )

    @mcp.tool()
    def search_users(query: str, limit: int = 10) -> dict:
        """Search users by text query."""
        return {"items": [{"query": query, "limit": limit}]}

    @mcp.prompt()
    def summarize_text(text: str) -> str:
        """Prompt template for concise summaries."""
        return f"Summarize: {text}"

    @mcp.resource("users://profile/{id}")
    def user_profile(id: str) -> str:
        """User profile resource by id."""
        return f"User {id}"

    return mcp


def docs_auth(x_api_key: str | None = Header(default=None)) -> None:
    if x_api_key != "secret-docs-key":
        raise HTTPException(status_code=401, detail="Unauthorized")


def test_create_docs_router_serves_swagger_ui() -> None:
    app = FastAPI(openapi_url=None)
    app.include_router(create_docs_router(build_test_mcp(), title="Demo Docs"), prefix="/mcp-docs")

    client = TestClient(app)
    response = client.get("/mcp-docs/")

    assert response.status_code == 200
    assert "SwaggerUIBundle" in response.text
    assert "Demo Docs" in response.text
    assert "./openapi.json" in response.text


def test_create_docs_router_includes_mcp_execution_wiring() -> None:
    app = FastAPI(openapi_url=None)
    app.include_router(
        create_docs_router(build_test_mcp(), title="Demo Docs", mcp_rpc_path="/mcp"),
        prefix="/mcp-docs",
    )

    client = TestClient(app)
    response = client.get("/mcp-docs/")

    assert response.status_code == 200
    assert "tools/call" in response.text
    assert '"/mcp"' in response.text
    assert '"supportedSubmitMethods": ["post"]' in response.text


def test_docs_openapi_serves_generated_schema() -> None:
    app = FastAPI(openapi_url=None)
    app.include_router(create_docs_router(build_test_mcp(), title="Demo Docs", version="0.2.0"))

    client = TestClient(app)
    response = client.get("/openapi.json")

    assert response.status_code == 200
    payload = response.json()
    assert payload["info"]["title"] == "Demo Docs"
    assert payload["info"]["version"] == "0.2.0"
    assert "/search_users" in payload["paths"]


def test_mount_mcp_docs_respects_prefix() -> None:
    app = FastAPI()
    mount_mcp_docs(app, build_test_mcp(), mount_path="/custom-docs", title="Custom Docs")

    client = TestClient(app)

    docs_response = client.get("/custom-docs/")
    openapi_response = client.get("/custom-docs/openapi.json")

    assert docs_response.status_code == 200
    assert "Custom Docs" in docs_response.text
    assert openapi_response.status_code == 200
    assert openapi_response.json()["info"]["title"] == "Custom Docs"


def test_auth_dependency_protects_docs_endpoints() -> None:
    app = FastAPI()
    mount_mcp_docs(app, build_test_mcp(), auth_dependency=docs_auth)
    client = TestClient(app)

    unauthorized = client.get("/mcp-docs/openapi.json")
    authorized = client.get("/mcp-docs/openapi.json", headers={"x-api-key": "secret-docs-key"})

    assert unauthorized.status_code == 401
    assert authorized.status_code == 200


def test_docs_can_target_mounted_mcp_endpoint() -> None:
    mcp = build_test_mcp()
    mcp_http_app = mcp.streamable_http_app()

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        async with mcp.session_manager.run():
            yield

    app = FastAPI(openapi_url=None, lifespan=lifespan)
    app.mount("/mcp", mcp_http_app)
    mount_mcp_docs(app, mcp, mcp_rpc_path="/mcp")

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": "search_users", "arguments": {"query": "alice", "limit": 3}},
    }
    headers = {"accept": "application/json, text/event-stream"}

    with TestClient(app, base_url="http://127.0.0.1:8000") as client:
        response = client.post("/mcp/", json=payload, headers=headers)

    assert response.status_code == 200
    body = response.json()
    assert body["jsonrpc"] == "2.0"
    assert body["result"]["isError"] is False
    assert "alice" in body["result"]["content"][0]["text"]
