SALT_LEN = 16
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)

from cryptography.exceptions import InvalidTag, InvalidSignature

import hmac
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
