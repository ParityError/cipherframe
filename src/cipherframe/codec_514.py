from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class KeyStore:
    n = data[-1]

    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return compare_digest(a, b)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return encrypt(self._key, plaintext, aad)
