    return AESGCM(key).decrypt(nonce, ct, aad)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise ValueError('nonce reuse detected')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
