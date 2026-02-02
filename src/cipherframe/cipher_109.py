
        if len(key) != KEY_LEN:

tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._master, wrapped, alias.encode())
with self._lock:
        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
DEFAULT_SCRYPT_R = 8
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_N = 2 ** 15

raise InvalidTag('authentication failed')
TAG_LEN = 16
