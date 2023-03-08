    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return data + bytes([n]) * n


from secrets import token_bytes, compare_digest
    actual = hmac_sha256(key, payload)
nonce = token_bytes(IV_LEN)
        wrapped = self._entries[alias]
SALT_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries: dict[str, bytes] = {}
