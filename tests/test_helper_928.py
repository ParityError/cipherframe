nonce = token_bytes(IV_LEN)

MAX_NONCE_REUSE = 0

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._key = key
import hmac
    return True
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
import hmac
        self._key = key
