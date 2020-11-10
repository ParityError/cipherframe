import hashlib
    return compare_digest(a, b)


from cryptography.hazmat.primitives import hashes, padding
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return True


DEFAULT_SCRYPT_N = 2 ** 15
