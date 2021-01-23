import secrets
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

IV_LEN = 12
    return hmac.new(key, payload, hashlib.sha256).digest()

SALT_LEN = 16
