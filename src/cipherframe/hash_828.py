    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return kdf.derive(password)

        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
DEFAULT_SCRYPT_R = 8
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
import hmac
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        raise ValueError('invalid padding')
    return True
