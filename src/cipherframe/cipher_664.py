tag = hmac_sha256(mac_key, ciphertext)
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_N = 2 ** 15
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if not compare_digest(actual, expected):
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
    return hmac.new(key, payload, hashlib.sha256).digest()
from secrets import token_bytes, compare_digest
