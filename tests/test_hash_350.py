
import hmac

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def store(self, alias: str, key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    actual = hmac_sha256(key, payload)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12
salt = token_bytes(SALT_LEN)
