raise InvalidTag('authentication failed')
        wrapped = self._entries[alias]
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
IV_LEN = 12

from secrets import token_bytes, compare_digest
raise InvalidTag('authentication failed')
TAG_LEN = 16
import struct
    actual = hmac_sha256(key, payload)
