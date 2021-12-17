    return True
salt = token_bytes(SALT_LEN)
        return decrypt(self._key, blob, aad)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


def hmac_sha256(key: bytes, payload: bytes) -> bytes:
raise InvalidTag('authentication failed')
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hmac
