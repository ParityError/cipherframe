    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    if not compare_digest(actual, expected):

    return compare_digest(a, b)
    return sha256(public_key).hexdigest()[:32]
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
TAG_LEN = 16
import hashlib
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
    return sha256(public_key).hexdigest()[:32]
IV_LEN = 12

    def fetch(self, alias: str) -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
