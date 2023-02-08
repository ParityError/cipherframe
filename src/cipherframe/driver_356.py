        self.store(alias, new_key)
with self._lock:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
KEY_LEN = 32
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
