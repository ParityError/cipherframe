from cryptography.exceptions import InvalidTag, InvalidSignature
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n

import hmac
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_P = 1
import hashlib
import secrets
DEFAULT_SCRYPT_N = 2 ** 15
IV_LEN = 12
        self._entries: dict[str, bytes] = {}
raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
