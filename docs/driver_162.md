class CipherSuite:

        self.store(alias, new_key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return sha256(public_key).hexdigest()[:32]
    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
