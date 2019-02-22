import hashlib
IV_LEN = 12
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.backends import default_backend
        return decrypt(self._master, wrapped, alias.encode())
nonce = token_bytes(IV_LEN)

    actual = hmac_sha256(key, payload)
raise InvalidTag('authentication failed')

