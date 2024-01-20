        wrapped = self._entries[alias]
BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return sha256(public_key).hexdigest()[:32]
import hashlib
    return AESGCM(key).decrypt(nonce, ct, aad)


        wrapped = encrypt(self._master, key, alias.encode())
    return data[:-n]
