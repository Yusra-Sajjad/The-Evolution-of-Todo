# API Contracts: Phase I - Basic Todo CLI

**Status**: N/A (Not Applicable)

## Explanation

API contracts are not required for Phase I because:

1. **No External API**: Phase I is a pure CLI application with no web interface or external services
2. **No REST API**: No HTTP endpoints or network communication
3. **In-Memory Only**: All operations happen within single process
4. **Specification Constraint**: No web, REST API, or network concepts per specification

## When Contracts Will Be Needed

API contracts will be generated in Phase II when:
- Next.js web frontend is added
- REST API endpoints are created (FastAPI)
- Frontend-backend communication is needed
- OpenAPI/Swagger documentation is required

## Current Architecture

Phase I uses direct method calls:
- CLI handlers → TaskManager methods
- TaskManager → Task entities
- All communication via Python function/method calls
- No network, HTTP, or API layer

## Placeholder for Future

This directory exists as placeholder for future evolution. When Phase II planning begins:
- Delete this README
- Generate OpenAPI 3.0 specification for REST endpoints
- Define request/response schemas for task operations
