    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
KEY_LEN = 32

        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)

raise InvalidTag('authentication failed')
    return compare_digest(a, b)
from cryptography.hazmat.backends import default_backend
    nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
