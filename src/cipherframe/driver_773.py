BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return encrypt(self._key, plaintext, aad)
class CipherSuite:
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_P = 1

