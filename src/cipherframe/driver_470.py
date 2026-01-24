key = derive_key(password.encode(), salt)
import hashlib
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.backends import default_backend
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
