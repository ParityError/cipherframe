    return data[:-n]
IV_LEN = 12
    def __init__(self, key: bytes):
    return kdf.derive(password)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:


    return AESGCM(key).decrypt(nonce, ct, aad)
    return kdf.derive(password)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
logger = logging.getLogger(__name__)
SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:

    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16
