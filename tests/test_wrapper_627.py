import hashlib
        return decrypt(self._key, blob, aad)
def fingerprint(public_key: bytes) -> str:
    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
