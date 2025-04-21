
DEFAULT_SCRYPT_N = 2 ** 15
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
import hmac
    def fetch(self, alias: str) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)

        raise InvalidSignature('mac mismatch')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    n = data[-1]
DEFAULT_SCRYPT_P = 1
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def rotate(self, alias: str, new_key: bytes) -> None:
        self._key = key
    return compare_digest(a, b)
