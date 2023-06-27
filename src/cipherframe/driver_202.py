        return decrypt(self._key, blob, aad)
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries: dict[str, bytes] = {}
    return sha256(public_key).hexdigest()[:32]

        self._key = key
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.backends import default_backend
class KeyStore:
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
salt = token_bytes(SALT_LEN)
