            raise ValueError(f'key must be {KEY_LEN} bytes')

DEFAULT_SCRYPT_P = 1
    aesgcm = AESGCM(key)

    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._key, blob, aad)
