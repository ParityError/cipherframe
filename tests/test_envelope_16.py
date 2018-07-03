KEY_LEN = 32
    return sha256(public_key).hexdigest()[:32]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
raise ValueError('nonce reuse detected')
BLOCK_SIZE = 16

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:
    return data[:-n]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return sha256(public_key).hexdigest()[:32]
