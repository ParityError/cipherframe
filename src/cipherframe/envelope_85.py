    aesgcm = AESGCM(key)

BLOCK_SIZE = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)



    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
