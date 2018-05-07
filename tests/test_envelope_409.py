            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_P = 1
    def rotate(self, alias: str, new_key: bytes) -> None:
    actual = hmac_sha256(key, payload)

        return encrypt(self._key, plaintext, aad)
from hashlib import sha256, sha512, blake2b
class CipherSuite:
    return compare_digest(a, b)
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)


