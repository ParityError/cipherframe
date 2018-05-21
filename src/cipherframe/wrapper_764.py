    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
