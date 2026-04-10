# Infotact CDOC IAM - Zero Trust Identity Provider

A centralized Zero Trust Identity and Access Management (IAM) system built with Flask and Keycloak SSO, featuring OpenID Connect authentication, JWT token-based authorization, and secure session management.

## 🚀 Features

- **Single Sign-On (SSO)** with Keycloak
- **OpenID Connect (OIDC)** authentication flow
- **JWT Token-based** authentication
- **Zero Trust Architecture** principles
- **Secure session management**
- **User profile and claims display**
- **Logout functionality** with Keycloak integration

## 🛠️ Tech Stack

- **Backend**: Python Flask
- **Authentication**: Keycloak 26.5.0
- **Protocol**: OpenID Connect (OIDC)
- **Libraries**: Authlib, Requests
- **Runtime**: Java 17+ (for Keycloak)

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.8+
- Java 17 or higher (for Keycloak)
- Git

## 🔧 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Nirali3003/infotact-cdoc-iam.git
cd infotact-cdoc-iam
```

### 2. Install Python Dependencies

```bash
pip install flask authlib requests
```

### 3. Download and Setup Keycloak

Download Keycloak 26.5.0:
```bash
# Download from https://www.keycloak.org/downloads
# Or use wget/curl
wget https://github.com/keycloak/keycloak/releases/download/26.5.0/keycloak-26.5.0.zip
unzip keycloak-26.5.0.zip
```

### 4. Start Keycloak Server

```bash
cd keycloak-26.5.0/bin
./kc.sh start-dev  # Linux/Mac
# OR
kc.bat start-dev   # Windows
```

Keycloak will start on `http://localhost:8080`

### 5. Configure Keycloak

#### Create Admin Account
1. Open `http://localhost:8080` in your browser
2. Create admin credentials (e.g., admin/admin)

#### Create Realm
1. Login to Keycloak Admin Console
2. Click on the realm dropdown (top-left)
3. Click "Create Realm"
4. Realm name: `infotact`
5. Click "Create"

#### Create Client
1. Go to "Clients" in the left menu
2. Click "Create client"
3. Client ID: `infotact-client`
4. Click "Next"
5. Enable "Client authentication"
6. Keep "Standard flow" enabled
7. Click "Next"
8. Set redirect URIs:
   - Valid redirect URIs: `http://localhost:5000/*`
   - Valid post logout redirect URIs: `http://localhost:5000`
   - Web origins: `http://localhost:5000`
9. Click "Save"

#### Get Client Secret
1. Go to the "Credentials" tab
2. Copy the "Client secret" value
3. Update `app.py` with this secret:
   ```python
   client_secret="YOUR-CLIENT-SECRET-HERE"
   ```

#### Create Test User
1. Go to "Users" in the left menu
2. Click "Create new user"
3. Fill in:
   - Username: `testuser`
   - Email: `test@infotact.com`
   - First name: `Test`
   - Last name: `User`
   - Email verified: ON
4. Click "Create"
5. Go to "Credentials" tab
6. Click "Set password"
7. Password: `test123`
8. Turn OFF "Temporary"
9. Click "Save"

### 6. Run the Flask Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## 🎯 Usage

1. Open your browser and navigate to `http://localhost:5000`
2. Click "Login with Keycloak"
3. Enter credentials:
   - Username: `testuser`
   - Password: `test123`
4. After successful login, you'll see:
   - Welcome message with your name
   - Email address
   - JWT claims (decoded token)
5. Click "Logout" to sign out

## 🔐 Security Configuration

### Important Security Notes

⚠️ **For Production Use:**

1. **Change Secret Keys**: Update `app.secret_key` in `app.py`
2. **Use HTTPS**: Enable SSL/TLS for both Flask and Keycloak
3. **Secure Client Secret**: Store client secret in environment variables
4. **Enable HTTPS Cookies**: Set `SESSION_COOKIE_SECURE = True`
5. **Configure Firewall**: Restrict access to Keycloak admin console
6. **Use Strong Passwords**: Enforce password policies in Keycloak

### Environment Variables (Recommended)

Create a `.env` file:
```env
FLASK_SECRET_KEY=your-secure-secret-key
KEYCLOAK_CLIENT_SECRET=your-client-secret
KEYCLOAK_SERVER_URL=http://localhost:8080
```

## 📁 Project Structure

```
infotact-cdoc-iam/
├── app.py              # Main Flask application
├── README.md           # Project documentation
├── .gitignore          # Git ignore rules
└── requirements.txt    # Python dependencies (optional)
```

## 🌐 Endpoints

- `/` - Home page (login page if not authenticated, user info if authenticated)
- `/login` - Initiates Keycloak login flow
- `/callback` - OAuth callback endpoint
- `/logout` - Logout and redirect to Keycloak logout

## 🧪 Testing

### Test Login Flow
1. Navigate to `http://localhost:5000`
2. Click "Login with Keycloak"
3. Verify redirect to Keycloak login page
4. Login with test credentials
5. Verify redirect back to Flask app with user info

### Test Logout Flow
1. While logged in, click "Logout"
2. Verify redirect to Keycloak logout
3. Verify session is cleared
4. Navigate back to `http://localhost:5000`
5. Verify you're logged out

## 🐛 Troubleshooting

### Common Issues

**Issue**: `ConnectionError` when accessing Keycloak
- **Solution**: Ensure Keycloak is running on port 8080

**Issue**: 404 error for realm
- **Solution**: Verify the "infotact" realm is created in Keycloak

**Issue**: Invalid client credentials
- **Solution**: Check that client secret in `app.py` matches Keycloak

**Issue**: Java not found
- **Solution**: Install Java 17+ and ensure it's in your PATH

## 📝 License

This project is part of Infotact Solutions CDOC Project 3.

## 👥 Contributors

- Nirali Rathod

## 🔗 Links

- [Keycloak Documentation](https://www.keycloak.org/documentation)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Authlib Documentation](https://docs.authlib.org/)
- [OpenID Connect Specification](https://openid.net/connect/)

## 📧 Support

For issues and questions, please open an issue on GitHub.

---

**Built with ❤️ for Zero Trust Security**
