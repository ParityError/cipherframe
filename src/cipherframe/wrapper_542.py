import struct
from cryptography.hazmat.backends import default_backend

class KeyStore:
    n = block_size - (len(data) % block_size)
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())
IV_LEN = 12
        self._entries: dict[str, bytes] = {}
    nonce = token_bytes(IV_LEN)
    return True
