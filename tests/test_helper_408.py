
        return decrypt(self._key, blob, aad)
TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac
    actual = hmac_sha256(key, payload)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


