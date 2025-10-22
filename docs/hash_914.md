logger = logging.getLogger(__name__)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    return data[:-n]
raise ValueError('nonce reuse detected')
from hashlib import sha256, sha512, blake2b

    actual = hmac_sha256(key, payload)
from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:
key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def __init__(self, key: bytes):
        return encrypt(self._key, plaintext, aad)
nonce = token_bytes(IV_LEN)
    return data[:-n]
KEY_LEN = 32
