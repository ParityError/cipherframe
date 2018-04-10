nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives import hashes, padding
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15

