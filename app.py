from flask import Flask, request, jsonify
import jwt  # PyJWT
import requests
from jwt import PyJWKClient

app = Flask(__name__)

# Example: public JWKS endpoint (replace with your provider’s)
JWKS_URL = "https://YOUR_DOMAIN/.well-known/jwks.json"
AUDIENCE = "your-api-audience"
ISSUER = "https://YOUR_DOMAIN/"

# Load JWKS client
jwks_client = PyJWKClient(JWKS_URL)

def verify_token(token):
    """Validate JWT against JWKS."""
    try:
        # Get signing key from JWKS
        signing_key = jwks_client.get_signing_key_from_jwt(token).key

        # Decode and verify JWT
        payload = jwt.decode(
            token,
            signing_key,
            algorithms=["RS256"],
            audience=AUDIENCE,
            issuer=ISSUER,
        )
        return payload
    except jwt.ExpiredSignatureError:
        raise Exception("Token has expired")
    except jwt.InvalidTokenError as e:
        raise Exception(f"Invalid token: {e}")

@app.before_request
def authenticate():
    """Extract and verify the Bearer token before each request."""
    if request.endpoint == 'public':
        return  # allow public endpoint

    auth_header = request.headers.get("Authorization", None)
    if not auth_header or not auth_header.startswith("Bearer "):
        return jsonify({"error": "Authorization header missing or invalid"}), 401

    token = auth_header.split(" ")[1]
    try:
        payload = verify_token(token)
        request.user = payload
    except Exception as e:
        return jsonify({"error": str(e)}), 401

@app.route("/public")
def public():
    return jsonify({"message": "This is a public endpoint"})

@app.route("/protected")
def protected():
    return jsonify({
        "message": "This is a protected endpoint",
        "user": request.user
    })

if __name__ == "__main__":
    app.run(debug=True)
