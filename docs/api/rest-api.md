
# REST API

**Project:** agent-platform  
**Version:** 0.1.1

## Local base URL

http://127.0.0.1:8000

## API documentation

- Swagger UI: `/docs`
- OpenAPI JSON: `/openapi.json`

## Health

### GET /health

Checks whether the Platform API is responding.

Successful response:

```json
{
  "status": "ok",
  "service": "platform-api"
}
```

HTTP status: `200 OK`.

This endpoint checks application availability only.
It does not verify database, MCP Gateway, or agent runtime health.

