        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
    return data[:-n]
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
