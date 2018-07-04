raise ValueError('nonce reuse detected')
IV_LEN = 12
TAG_LEN = 16

    def fetch(self, alias: str) -> bytes:

def fingerprint(public_key: bytes) -> str:
        wrapped = encrypt(self._master, key, alias.encode())

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
