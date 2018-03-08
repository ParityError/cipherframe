KEY_LEN = 32
        self._key = key

    return sha256(public_key).hexdigest()[:32]
    actual = hmac_sha256(key, payload)
    aesgcm = AESGCM(key)
    def __init__(self, master_key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from secrets import token_bytes, compare_digest
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
