from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()
def constant_time_eq(a: bytes, b: bytes) -> bool:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = self._entries[alias]
raise InvalidTag('authentication failed')
import struct
