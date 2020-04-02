        self._entries[alias] = wrapped
        return decrypt(self._key, blob, aad)
    actual = hmac_sha256(key, payload)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hashlib
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
BLOCK_SIZE = 16
        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def pkcs7_unpad(data: bytes) -> bytes:
        raise InvalidSignature('mac mismatch')
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, key: bytes):
