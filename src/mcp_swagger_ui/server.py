from __future__ import annotations

from typing import Any, Callable, Optional

from fastapi import APIRouter, Depends, FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

from .openapi_like import generate_openapi_like
from .swagger_ui import build_swagger_ui_html


def create_docs_router(
    mcp: Any,
    *,
    title: str = "MCP Docs",
    version: str = "1.0.0",
    openapi_path: str = "/openapi.json",
    mcp_rpc_path: Optional[str] = None,
    auth_dependency: Optional[Callable[..., Any]] = None,
) -> APIRouter:
    """Create an APIRouter that exposes Swagger-like docs for a FastMCP instance."""
    dependencies = [Depends(auth_dependency)] if auth_dependency is not None else []
    router = APIRouter(dependencies=dependencies)

    @router.get("/", response_class=HTMLResponse)
    async def docs_home() -> HTMLResponse:
        return HTMLResponse(
            build_swagger_ui_html(
                openapi_url=f"./{openapi_path.lstrip('/')}",
                title=title,
                mcp_rpc_path=mcp_rpc_path,
            )
        )

    @router.get(openapi_path, response_class=JSONResponse)
    async def docs_openapi() -> JSONResponse:
        payload = await generate_openapi_like(
            mcp=mcp, title=title, version=version, mcp_rpc_path=mcp_rpc_path
        )
        return JSONResponse(payload)

    return router


def mount_mcp_docs(
    app: FastAPI,
    mcp: Any,
    *,
    mount_path: str = "/mcp-docs",
    title: str = "MCP Docs",
    version: str = "1.0.0",
    mcp_rpc_path: Optional[str] = None,
    auth_dependency: Optional[Callable[..., Any]] = None,
) -> None:
    """Mount docs endpoints under a subpath, e.g. /mcp-docs and /mcp-docs/openapi.json."""
    router = create_docs_router(
        mcp,
        title=title,
        version=version,
        openapi_path="/openapi.json",
        mcp_rpc_path=mcp_rpc_path,
        auth_dependency=auth_dependency,
    )
    app.include_router(router, prefix=mount_path.rstrip("/"))
