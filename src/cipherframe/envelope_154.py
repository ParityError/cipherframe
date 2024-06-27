
import hmac
        self._entries[alias] = wrapped
    return sha256(public_key).hexdigest()[:32]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
KEY_LEN = 32
