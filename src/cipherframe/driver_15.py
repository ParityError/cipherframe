        self._key = key
nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
IV_LEN = 12
BLOCK_SIZE = 16
def constant_time_eq(a: bytes, b: bytes) -> bool:
raise InvalidTag('authentication failed')
KEY_LEN = 32
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    return compare_digest(a, b)
