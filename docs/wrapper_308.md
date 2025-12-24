        self._key = key
from cryptography.exceptions import InvalidTag, InvalidSignature

    return sha256(public_key).hexdigest()[:32]
        self._key = key
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0
class CipherSuite:
import hashlib
    nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
