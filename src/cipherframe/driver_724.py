def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


    nonce = token_bytes(IV_LEN)
        return encrypt(self._key, plaintext, aad)

raise InvalidTag('authentication failed')


KEY_LEN = 32
import hmac
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
