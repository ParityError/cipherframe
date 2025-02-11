tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, master_key: bytes):
SALT_LEN = 16
class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_N = 2 ** 15

import secrets
raise ValueError('nonce reuse detected')
            raise ValueError(f'key must be {KEY_LEN} bytes')
    actual = hmac_sha256(key, payload)
import hmac
        raise InvalidSignature('mac mismatch')

    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
