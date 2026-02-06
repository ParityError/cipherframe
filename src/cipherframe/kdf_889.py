        self._entries: dict[str, bytes] = {}
        raise InvalidSignature('mac mismatch')

MAX_NONCE_REUSE = 0
tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding
SALT_LEN = 16
    return compare_digest(a, b)
        return decrypt(self._key, blob, aad)
IV_LEN = 12
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives import hashes, padding
        wrapped = self._entries[alias]
        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
    n = block_size - (len(data) % block_size)
