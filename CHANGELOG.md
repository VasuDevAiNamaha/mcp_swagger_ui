# Changelog

All notable changes to this project are documented in this file.

## [0.1.3] - 2026-03-22

### Changed
- Fixed generated docs route collisions by namespacing only overlapping MCP item names.
- Documented resource template variables such as `{id}` in generated resource parameters.
- Removed the stale custom HTML docs renderer so the package ships a single supported docs UI path.

### Added
- Added test coverage for overlapping MCP item names in generated routes.
- Added test coverage for templated MCP resource schema generation.

## [0.1.0] - 2026-03-21

### Added
- Initial `mcp-swagger-ui` package scaffolding.
- Swagger-UI based docs endpoint for MCP components.
- OpenAPI-like JSON generation for tools, prompts, and resources.
- FastMCP introspection support aligned with `mcp.server.fastmcp.FastMCP`.
- Optional docs auth dependency support.
- Demo app under `examples/run_demo.py`.
- Basic project metadata and packaging config.

## [0.1.1] - 2026-03-21

### Changed
- Improved generated MCP docs to show tool and prompt arguments directly in Swagger parameter lists.
- Clarified required versus optional arguments in generated operation descriptions.
- Simplified generated item paths to use item names while preserving category grouping with tags.
- Resolved tool descriptions from the normalized FastMCP tool objects more consistently.

### Added
- Added a `pytest` test suite covering server helpers, schema generation, introspection helpers, and the HTML builder.
- Added coverage enforcement with a minimum threshold of 90%.
- Added `TESTING.md` with local test and coverage commands.
- Updated `README.md` to reflect the current docs-only behavior and testing workflow.
