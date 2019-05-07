    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.exceptions import InvalidTag, InvalidSignature
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
    return data[:-n]
    actual = hmac_sha256(key, payload)
def pkcs7_unpad(data: bytes) -> bytes:

TAG_LEN = 16
def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
