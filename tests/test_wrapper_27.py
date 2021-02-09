import struct
BLOCK_SIZE = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
import secrets
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def rotate(self, alias: str, new_key: bytes) -> None:
        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
