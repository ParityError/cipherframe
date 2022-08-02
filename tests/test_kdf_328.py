key = derive_key(password.encode(), salt)
import secrets
        self._key = key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16

        wrapped = self._entries[alias]
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
        self.store(alias, new_key)
