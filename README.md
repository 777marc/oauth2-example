# OAuth2 JWT Verification Example (Flask)

A minimal Flask example that shows how to validate incoming Bearer JWTs using a provider's JWKS (JSON Web Key Set). The app uses PyJWT's `PyJWKClient` to fetch and cache signing keys and verifies tokens with RS256.

## Files

- `app.py` — The Flask app. Contains middleware (`@app.before_request`) that validates an incoming `Authorization: Bearer <token>` header for protected endpoints.
- `requirements.txt` — Python dependencies inferred from the imports.

## Features

- Verifies JWT signature using JWKS.
- Validates `aud` (audience) and `iss` (issuer) claims.
- Two example endpoints:
  - `GET /public` — No authentication required.
  - `GET /protected` — Requires a valid Bearer token.

## Configuration

Edit the top of `app.py` and set the following values to match your OAuth2/OpenID Connect provider and API configuration:

- `JWKS_URL` — URL to the provider's JWKS endpoint (e.g. `https://example.com/.well-known/jwks.json`).
- `AUDIENCE` — The expected audience value for your API (the `aud` claim).
- `ISSUER` — The expected issuer value (the `iss` claim).

Example:

```python
JWKS_URL = "https://your-domain/.well-known/jwks.json"
AUDIENCE = "https://api.example.com"
ISSUER = "https://your-domain/"
```

## Installation

1. Create and activate a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r .\requirements.txt
```

## Running the app

Start the Flask app in development mode:

```powershell
python .\app.py
```

The server will run on `http://127.0.0.1:5000/` by default.

## Usage

- Public endpoint (no token required):

```powershell
curl http://127.0.0.1:5000/public
```

- Protected endpoint (include Bearer token):

```powershell
curl -H "Authorization: Bearer <ACCESS_TOKEN>" http://127.0.0.1:5000/protected
```

If the token is missing, invalid, expired, or fails verification, the app returns HTTP 401 with a JSON error message.

## Testing

This repository doesn't include automated tests. For manual testing, obtain a valid JWT from your identity provider (configured for the `AUDIENCE` and issued by `ISSUER`) and call the `/protected` endpoint.

## Next steps / Improvements

- Add structured logging and better error handling.
- Add unit tests with mocked JWKS responses.
- Support introspection or token caching strategies for performance.

## License

This example is provided as-is for educational purposes.
