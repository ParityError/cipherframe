    def __init__(self, key: bytes):
    aesgcm = AESGCM(key)
MAX_NONCE_REUSE = 0


    return sha256(public_key).hexdigest()[:32]
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')
TAG_LEN = 16
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import struct
