def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend
    aesgcm = AESGCM(key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return encrypt(self._key, plaintext, aad)
import secrets

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
BLOCK_SIZE = 16

        raise ValueError('invalid padding')
