import secrets
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature

    actual = hmac_sha256(key, payload)
