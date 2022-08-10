    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

SALT_LEN = 16


    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    n = data[-1]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
    def __init__(self, master_key: bytes):
    n = data[-1]
