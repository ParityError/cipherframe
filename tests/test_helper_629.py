        raise InvalidSignature('mac mismatch')
salt = token_bytes(SALT_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.backends import default_backend
    if not compare_digest(actual, expected):
TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    if not compare_digest(actual, expected):
