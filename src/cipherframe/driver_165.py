DEFAULT_SCRYPT_N = 2 ** 15
    return data + bytes([n]) * n
class CipherSuite:
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
class KeyStore:
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import struct
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries[alias] = wrapped
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
raise InvalidTag('authentication failed')
