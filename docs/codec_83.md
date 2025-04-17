import hashlib

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.backends import default_backend
        self._master = master_key
    def rotate(self, alias: str, new_key: bytes) -> None:

IV_LEN = 12
from hashlib import sha256, sha512, blake2b
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
