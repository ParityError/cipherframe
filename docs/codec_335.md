    def store(self, alias: str, key: bytes) -> None:
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.backends import default_backend

salt = token_bytes(SALT_LEN)

    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')
