from __future__ import annotations

from mcp_swagger_ui.swagger_ui import build_swagger_ui_html


def test_build_swagger_ui_html_without_rpc_disables_submit_methods() -> None:
    html = build_swagger_ui_html(openapi_url="./openapi.json", title="Docs")

    assert "SwaggerUIBundle" in html
    assert '"supportedSubmitMethods": []' in html
    assert '"./openapi.json"' in html


def test_build_swagger_ui_html_with_rpc_path_wires_request_interceptor() -> None:
    html = build_swagger_ui_html(openapi_url="./openapi.json", title="Docs", mcp_rpc_path="/mcp")

    assert '"supportedSubmitMethods": ["post"]' in html
    assert "tools/call" in html
    assert 'operation[\'x-mcp-name\']' in html
    assert 'new URL(mcpRpcPath, window.location.origin).toString()' in html
