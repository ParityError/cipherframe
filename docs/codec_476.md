class CipherSuite:
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
        self._key = key

    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
import hmac
    if not compare_digest(actual, expected):
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
import hmac
    nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
        return encrypt(self._key, plaintext, aad)
