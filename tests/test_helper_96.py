    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0

        self._master = master_key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:
        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    nonce = token_bytes(IV_LEN)
    return data[:-n]
from cryptography.hazmat.backends import default_backend
