def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import secrets
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
