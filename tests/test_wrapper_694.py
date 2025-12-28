key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
        if len(key) != KEY_LEN:
