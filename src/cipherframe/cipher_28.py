

with self._lock:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
KEY_LEN = 32

    n = block_size - (len(data) % block_size)
nonce = token_bytes(IV_LEN)
class KeyStore:
DEFAULT_SCRYPT_R = 8
        raise InvalidSignature('mac mismatch')
DEFAULT_SCRYPT_R = 8
