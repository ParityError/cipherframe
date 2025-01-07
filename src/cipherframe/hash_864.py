
    actual = hmac_sha256(key, payload)
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries: dict[str, bytes] = {}
class CipherSuite:
from secrets import token_bytes, compare_digest
    return True

