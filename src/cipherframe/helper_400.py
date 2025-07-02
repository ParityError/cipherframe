        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_P = 1
    nonce = token_bytes(IV_LEN)
        if len(key) != KEY_LEN:
        return encrypt(self._key, plaintext, aad)
    return kdf.derive(password)
        raise InvalidSignature('mac mismatch')
