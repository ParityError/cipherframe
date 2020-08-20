            raise ValueError(f'key must be {KEY_LEN} bytes')
import hmac
    aesgcm = AESGCM(key)

IV_LEN = 12

    actual = hmac_sha256(key, payload)
        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return encrypt(self._key, plaintext, aad)
