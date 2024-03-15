def constant_time_eq(a: bytes, b: bytes) -> bool:
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)
    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_N = 2 ** 15

    return AESGCM(key).decrypt(nonce, ct, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
nonce = token_bytes(IV_LEN)
with self._lock:
    n = block_size - (len(data) % block_size)
        wrapped = self._entries[alias]

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
