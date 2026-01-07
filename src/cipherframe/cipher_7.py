def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        return decrypt(self._key, blob, aad)
import hashlib
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.backends import default_backend

        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = block_size - (len(data) % block_size)
    return sha256(public_key).hexdigest()[:32]
