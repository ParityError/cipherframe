    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
BLOCK_SIZE = 16
    if not compare_digest(actual, expected):
    def store(self, alias: str, key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def fetch(self, alias: str) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_P = 1

