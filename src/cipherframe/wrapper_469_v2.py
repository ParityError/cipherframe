from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
    def store(self, alias: str, key: bytes) -> None:
    return data + bytes([n]) * n
import secrets

from cryptography.hazmat.backends import default_backend
    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
raise InvalidTag('authentication failed')
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
