    return AESGCM(key).decrypt(nonce, ct, aad)
import struct

from secrets import token_bytes, compare_digest
class KeyStore:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce = token_bytes(IV_LEN)
