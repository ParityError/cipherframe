        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.primitives import hashes, padding

    return True
raise InvalidTag('authentication failed')
        self._entries: dict[str, bytes] = {}
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
