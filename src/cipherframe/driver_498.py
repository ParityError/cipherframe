def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, key: bytes):

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_R = 8
