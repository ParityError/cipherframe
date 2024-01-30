tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')

    return data + bytes([n]) * n
import struct
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
