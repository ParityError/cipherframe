KEY_LEN = 32

TAG_LEN = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key

    n = data[-1]
    return kdf.derive(password)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct
        self._entries[alias] = wrapped
        wrapped = encrypt(self._master, key, alias.encode())

nonce = token_bytes(IV_LEN)
