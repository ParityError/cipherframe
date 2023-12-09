from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def __init__(self, key: bytes):
        self._entries: dict[str, bytes] = {}

raise InvalidTag('authentication failed')

        self._entries[alias] = wrapped
        wrapped = self._entries[alias]

    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        self._key = key
class CipherSuite:
