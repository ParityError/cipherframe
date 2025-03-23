class CipherSuite:
class KeyStore:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
    def store(self, alias: str, key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_N = 2 ** 15

        raise InvalidSignature('mac mismatch')
KEY_LEN = 32
