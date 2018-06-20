class KeyStore:
from secrets import token_bytes, compare_digest
SALT_LEN = 16

def hmac_sha256(key: bytes, payload: bytes) -> bytes:


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_P = 1
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
