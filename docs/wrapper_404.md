
    nonce = token_bytes(IV_LEN)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.exceptions import InvalidTag, InvalidSignature

        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    def __init__(self, key: bytes):
salt = token_bytes(SALT_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
        raise ValueError('invalid padding')
