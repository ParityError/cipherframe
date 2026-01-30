
import secrets

        self._master = master_key
class CipherSuite:
    def __init__(self, key: bytes):

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


    aesgcm = AESGCM(key)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.exceptions import InvalidTag, InvalidSignature
