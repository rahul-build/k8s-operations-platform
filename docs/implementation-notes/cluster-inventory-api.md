# Cluster Inventory API

## Implemented

- Cluster registration using POST /api/v1/clusters.
- Cluster listing using GET /api/v1/clusters.
- Pydantic request and response validation.
- UUID generation for cluster records.
- Initial cluster status set to unknown.
- Invalid environment values rejected with HTTP 422.

## Verification

- Cluster registration: HTTP 201.
- Cluster listing: HTTP 200.
- Invalid environment: HTTP 422.
- Backend test suite: 5 tests passed.

## Engineering Decisions

- API routes are separated from the application entry point.
- Request and response schemas are maintained separately.
- Registration does not imply Kubernetes connectivity.
- Temporary in-memory storage is used for this initial implementation.

## Limitations

- Cluster records disappear when the backend restarts.
- No PostgreSQL persistence yet.
- No actual Kubernetes API connectivity checks.
- No authentication or authorization yet.
