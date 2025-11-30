class Config():
    DEBUG = False
    SQLALCHEMY_TRACK_MODIFICATIONS = True
    
class LocalDevelopmentConfig(Config):
    #configuration
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///psv2.db'
    
    #cofig for security
    SECRET_KEY = "this-is-a-secret-key" #hash user creds in session
    SECURITY_PASSWORD_HASH = "bcrypt" # mechanism to hash passwords
    SECURITY_PASSWORD_SALT = "this-is-a-password-salt" # helps in hashing the passwords
    WTF_CSRF_ENABLED = False
    SECURITY_TOKEN_AUTHENTICATION_HEADER = "Authentication-Token"