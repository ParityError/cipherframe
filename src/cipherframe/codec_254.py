    def rotate(self, alias: str, new_key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)

    nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
key = derive_key(password.encode(), salt)

    def rotate(self, alias: str, new_key: bytes) -> None:

def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_unpad(data: bytes) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
