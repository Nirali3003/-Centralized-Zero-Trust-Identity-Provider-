from flask import Flask, redirect, session
from authlib.integrations.flask_client import OAuth
import json, os

app = Flask(__name__)
app.secret_key = "your-secret-key-change-this-in-production-12345"
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
app.config['SESSION_COOKIE_SECURE'] = False
app.config['SESSION_COOKIE_HTTPONLY'] = True

oauth = OAuth(app)
keycloak = oauth.register(
    name="keycloak",
    client_id="infotact-client",
    client_secret="k4I0v86IDlFaJ3PSmBBsQSujQc4drinV",
    server_metadata_url="http://localhost:8080/realms/infotact/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile"},
    authorize_params={"kc_idp_hint": ""}
)

@app.route("/")
def home():
    user = session.get("user")
    if user:
        claims = json.dumps(user, indent=2)
        return f"""<html><body style='font-family:Arial;padding:30px;background:#1a1a2e;color:#eee'>
        <h1 style='color:#00d4ff'>Infotact Solutions - Zero Trust Portal</h1>
        <h2 style='color:#00ff88'>Welcome, {user.get('name','User')}!</h2>
        <p>Email: {user.get('email','')}</p>
        <h3 style='color:#ffaa00'>JWT Claims (decoded token):</h3>
        <pre style='background:#0f0f23;padding:20px;border-radius:8px;color:#00ff88'>{claims}</pre>
        <a href='/logout' style='color:#ff6b6b'>Logout</a>
        </body></html>"""
    return """<html><body style='font-family:Arial;padding:30px;background:#1a1a2e;color:#eee;text-align:center'>
    <h1 style='color:#00d4ff'>Infotact Solutions</h1>
    <h2>Zero Trust Identity Portal</h2>
    <p>Powered by Keycloak SSO</p>
    <a href='/login' style='background:#00d4ff;color:#000;padding:12px 30px;border-radius:5px;text-decoration:none;font-weight:bold'>Login with Keycloak</a>
    </body></html>"""

@app.route("/login")
def login():
    session.clear()
    return keycloak.authorize_redirect(
        redirect_uri="http://localhost:5000/callback",
        _external=True
    )

@app.route("/callback")
def callback():
    try:
        token = keycloak.authorize_access_token()
        userinfo = token.get("userinfo")
        # Store both userinfo and id_token in session
        session["user"] = userinfo
        session["id_token"] = token.get("id_token")
        return redirect("/")
    except Exception as e:
        session.clear()
        return redirect("/")

@app.route("/logout")
def logout():
    # Get the ID token before clearing session
    id_token = session.get("id_token")
    session.clear()
    
    # Build logout URL
    keycloak_logout_url = "http://localhost:8080/realms/infotact/protocol/openid-connect/logout"
    redirect_url = "http://localhost:5000"
    
    # If we have an ID token, include it in the logout request
    if id_token:
        return redirect(f"{keycloak_logout_url}?id_token_hint={id_token}&post_logout_redirect_uri={redirect_url}")
    else:
        # Fallback: just clear session and redirect to home
        return redirect("/")

if __name__ == "__main__":
    app.run(port=5000, debug=True)
