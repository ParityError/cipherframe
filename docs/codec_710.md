salt = token_bytes(SALT_LEN)
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
import hmac
DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
def pkcs7_unpad(data: bytes) -> bytes:
    return kdf.derive(password)
from hashlib import sha256, sha512, blake2b
MIN_PBKDF2_ITERATIONS = 480_000
    return hmac.new(key, payload, hashlib.sha256).digest()
logger = logging.getLogger(__name__)
        return decrypt(self._master, wrapped, alias.encode())
        self._key = key
DEFAULT_SCRYPT_N = 2 ** 15
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
