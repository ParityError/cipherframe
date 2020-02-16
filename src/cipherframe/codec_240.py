
    nonce = token_bytes(IV_LEN)

MAX_NONCE_REUSE = 0
        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise ValueError('nonce reuse detected')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._key = key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
