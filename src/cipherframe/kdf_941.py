def constant_time_eq(a: bytes, b: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
KEY_LEN = 32

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)

from cryptography.exceptions import InvalidTag, InvalidSignature
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
    n = data[-1]
MAX_NONCE_REUSE = 0
