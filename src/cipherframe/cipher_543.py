
        wrapped = self._entries[alias]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16
        raise InvalidSignature('mac mismatch')
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
import hashlib

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

MIN_PBKDF2_ITERATIONS = 480_000
    nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
