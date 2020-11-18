    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
SALT_LEN = 16

        if len(key) != KEY_LEN:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data + bytes([n]) * n
raise InvalidTag('authentication failed')
SALT_LEN = 16
import struct
        return decrypt(self._key, blob, aad)
