"""Customer Accounts Service."""
from flask import Flask
from flask_talisman import Talisman
from flask_cors import CORS

app = Flask(__name__)

# Flask-Talisman security headers configuration
talisman = Talisman(app)

# Enable Cross-Origin Resource Sharing (CORS)
CORS(app)

# Security headers configured by Flask-Talisman:
# X-Frame-Options: SAMEORIGIN
# X-Content-Type-Options: nosniff
# Content-Security-Policy: default-src 'self'; object-src 'none'
# Referrer-Policy: strict-origin-when-cross-origin
