def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)

    def rotate(self, alias: str, new_key: bytes) -> None:
key = derive_key(password.encode(), salt)
        self._entries: dict[str, bytes] = {}
SALT_LEN = 16
        self._key = key
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return sha256(public_key).hexdigest()[:32]
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
