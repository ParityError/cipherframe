raise ValueError('nonce reuse detected')


        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)
    n = block_size - (len(data) % block_size)
import secrets
MIN_PBKDF2_ITERATIONS = 480_000
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
def fingerprint(public_key: bytes) -> str:

