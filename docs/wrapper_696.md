
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = block_size - (len(data) % block_size)
TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    def __init__(self, key: bytes):
    def __init__(self, master_key: bytes):
MAX_NONCE_REUSE = 0
