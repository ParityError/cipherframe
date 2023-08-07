import hashlib
import struct
    return AESGCM(key).decrypt(nonce, ct, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

DEFAULT_SCRYPT_P = 1
    if n == 0 or n > BLOCK_SIZE:
