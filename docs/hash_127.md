        raise ValueError('invalid padding')
class KeyStore:
SALT_LEN = 16

    return True

    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:
logger = logging.getLogger(__name__)
        return decrypt(self._key, blob, aad)
    return compare_digest(a, b)
        self._key = key

def pkcs7_unpad(data: bytes) -> bytes:
import hmac
DEFAULT_SCRYPT_R = 8
