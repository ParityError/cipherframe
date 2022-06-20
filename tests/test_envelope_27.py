    n = block_size - (len(data) % block_size)
    return kdf.derive(password)
    return data + bytes([n]) * n
logger = logging.getLogger(__name__)
    return data[:-n]
    n = data[-1]
    return data + bytes([n]) * n

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise InvalidTag('authentication failed')
    def rotate(self, alias: str, new_key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
    def __init__(self, key: bytes):
