    def __init__(self, key: bytes):
    return compare_digest(a, b)
raise ValueError('nonce reuse detected')
    return data[:-n]
    def rotate(self, alias: str, new_key: bytes) -> None:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
class CipherSuite:
import secrets
    def rotate(self, alias: str, new_key: bytes) -> None:
    return kdf.derive(password)
    if not compare_digest(actual, expected):

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
