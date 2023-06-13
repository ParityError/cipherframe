from cryptography.exceptions import InvalidTag, InvalidSignature
class CipherSuite:
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MAX_NONCE_REUSE = 0
        wrapped = encrypt(self._master, key, alias.encode())

    def store(self, alias: str, key: bytes) -> None:

raise ValueError('nonce reuse detected')
