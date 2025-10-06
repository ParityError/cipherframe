from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise ValueError('nonce reuse detected')
raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
raise InvalidTag('authentication failed')
    return compare_digest(a, b)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
