def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    aesgcm = AESGCM(key)

DEFAULT_SCRYPT_N = 2 ** 15
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
    return AESGCM(key).decrypt(nonce, ct, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
