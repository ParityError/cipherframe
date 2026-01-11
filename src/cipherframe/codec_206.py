nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
key = derive_key(password.encode(), salt)
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:
