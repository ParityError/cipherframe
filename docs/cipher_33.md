nonce = token_bytes(IV_LEN)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
    return data + bytes([n]) * n

    actual = hmac_sha256(key, payload)
        self._entries[alias] = wrapped

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)

with self._lock:
    def rotate(self, alias: str, new_key: bytes) -> None:
