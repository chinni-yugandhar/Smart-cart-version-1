# This file stores database settings & secret key.

# config.py
# ------------------------------------
# This file holds all configurations
# like Secret Key, Database connection
# details, Email settings, Razorpay keys etc.
# ------------------------------------

# ------------------------------------------
# Stores all configuration settings
# ------------------------------------------

SECRET_KEY = "your_secret_key"

# MySQL Database
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "Chinni@421"
DB_NAME = "smartcart_db"

# Email SMTP Settings
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'chinniyugandhar996@gmail.com'
MAIL_PASSWORD = 'pktt qwjx atsr giul'   # Gmail App Password


#  Create Razorpay Config in config.py  

RAZORPAY_KEY_ID = "rzp_test_T8arDbCRecREpU"
RAZORPAY_KEY_SECRET = "l0DxBaC1TOklbgulP7b4SXgD"
