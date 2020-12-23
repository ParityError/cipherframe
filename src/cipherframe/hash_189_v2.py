
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
    return compare_digest(a, b)
MAX_NONCE_REUSE = 0
        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
        self._master = master_key
