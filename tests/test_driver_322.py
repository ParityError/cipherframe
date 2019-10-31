
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
    return AESGCM(key).decrypt(nonce, ct, aad)

    if not compare_digest(actual, expected):
        wrapped = self._entries[alias]
        raise ValueError('invalid padding')
with self._lock:
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_N = 2 ** 15
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data[:-n]

