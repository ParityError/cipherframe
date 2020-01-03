IV_LEN = 12

import struct

    return sha256(public_key).hexdigest()[:32]

        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0

    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return AESGCM(key).decrypt(nonce, ct, aad)
    def rotate(self, alias: str, new_key: bytes) -> None:
