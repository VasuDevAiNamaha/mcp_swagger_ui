from __future__ import annotations

import json
from typing import Optional

from fastapi.encoders import jsonable_encoder
from fastapi.openapi.docs import swagger_ui_default_parameters


def build_swagger_ui_html(
    *,
    openapi_url: str,
    title: str,
    mcp_rpc_path: Optional[str] = None,
) -> str:
    parameters = dict(swagger_ui_default_parameters)
    parameters["supportedSubmitMethods"] = ["post"] if mcp_rpc_path else []
    parameters_json = json.dumps(jsonable_encoder(parameters))
    openapi_url_json = json.dumps(openapi_url)
    title_json = json.dumps(title)
    mcp_rpc_path_json = json.dumps(mcp_rpc_path)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{title}</title>
  <link rel="stylesheet" type="text/css" href="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css">
  <link rel="shortcut icon" href="https://fastapi.tiangolo.com/img/favicon.png">
</head>
<body>
  <div id="swagger-ui"></div>
  <script src="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-standalone-preset.js"></script>
  <script>
    const openApiUrl = {openapi_url_json};
    const pageTitle = {title_json};
    const mcpRpcPath = {mcp_rpc_path_json};
    const swaggerUiParameters = {parameters_json};

    async function loadSpec() {{
      const response = await fetch(openApiUrl);
      return await response.json();
    }}

    function operationMap(spec) {{
      const mapping = {{}};
      for (const [route, methods] of Object.entries(spec.paths || {{}})) {{
        for (const [method, operation] of Object.entries(methods || {{}})) {{
          mapping[`${{method.toUpperCase()}} ${{route}}`] = operation;
        }}
      }}
      return mapping;
    }}

    function buildRpcRequest(operation, request) {{
      if (!mcpRpcPath || operation['x-mcp-kind'] !== 'tool') {{
        return request;
      }}

      let argumentsPayload = {{}};
      if (request.body) {{
        try {{
          argumentsPayload = typeof request.body === 'string'
            ? JSON.parse(request.body)
            : request.body;
        }} catch (_) {{
          argumentsPayload = {{}};
        }}
      }}

      const nextRequest = request;
      nextRequest.url = new URL(mcpRpcPath, window.location.origin).toString();
      nextRequest.method = 'POST';
      nextRequest.headers = nextRequest.headers || {{}};
      nextRequest.headers['content-type'] = 'application/json';
      nextRequest.headers['accept'] = 'application/json, text/event-stream';
      nextRequest.body = JSON.stringify({{
        jsonrpc: '2.0',
        id: 'swagger-ui',
        method: 'tools/call',
        params: {{
          name: operation['x-mcp-name'],
          arguments: argumentsPayload || {{}},
        }},
      }});
      return nextRequest;
    }}

    async function init() {{
      const spec = await loadSpec();
      const operations = operationMap(spec);

      SwaggerUIBundle({{
        spec,
        dom_id: '#swagger-ui',
        layout: 'BaseLayout',
        deepLinking: true,
        presets: [
          SwaggerUIBundle.presets.apis,
          SwaggerUIStandalonePreset,
        ],
        requestInterceptor: (request) => {{
          const url = new URL(request.url, window.location.origin);
          const key = `${{(request.method || 'GET').toUpperCase()}} ${{url.pathname}}`;
          const operation = operations[key];
          return operation ? buildRpcRequest(operation, request) : request;
        }},
        ...swaggerUiParameters,
      }});
      document.title = pageTitle;
    }}

    init();
  </script>
</body>
</html>
"""
