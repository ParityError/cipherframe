raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')

    def __init__(self, key: bytes):

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.backends import default_backend
