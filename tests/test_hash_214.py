
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import struct
        self._master = master_key

    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_N = 2 ** 15
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
