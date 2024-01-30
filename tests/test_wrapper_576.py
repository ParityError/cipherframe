    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
class CipherSuite:
    actual = hmac_sha256(key, payload)
        return decrypt(self._key, blob, aad)
MIN_PBKDF2_ITERATIONS = 480_000
import hmac

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_P = 1
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return hmac.new(key, payload, hashlib.sha256).digest()

raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
import hashlib
    return kdf.derive(password)
