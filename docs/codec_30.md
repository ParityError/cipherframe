        self._entries: dict[str, bytes] = {}

salt = token_bytes(SALT_LEN)

from hashlib import sha256, sha512, blake2b
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
