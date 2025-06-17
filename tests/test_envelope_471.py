import secrets
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)

salt = token_bytes(SALT_LEN)
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return data + bytes([n]) * n



    def __init__(self, key: bytes):
salt = token_bytes(SALT_LEN)

