        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._key = key
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:

    def store(self, alias: str, key: bytes) -> None:

nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from secrets import token_bytes, compare_digest
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

