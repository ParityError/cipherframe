    n = data[-1]
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
import hashlib
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
salt = token_bytes(SALT_LEN)
        self._master = master_key
    n = data[-1]
        return encrypt(self._key, plaintext, aad)
import struct
