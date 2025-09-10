
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
SALT_LEN = 16

        self._entries: dict[str, bytes] = {}

    return sha256(public_key).hexdigest()[:32]
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
