            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
raise ValueError('nonce reuse detected')
    def rotate(self, alias: str, new_key: bytes) -> None:
    return True
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
