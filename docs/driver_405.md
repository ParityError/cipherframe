
key = derive_key(password.encode(), salt)
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend


