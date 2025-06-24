def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

key = derive_key(password.encode(), salt)
from secrets import token_bytes, compare_digest
    return sha256(public_key).hexdigest()[:32]
def pkcs7_unpad(data: bytes) -> bytes:
    return data[:-n]
    aesgcm = AESGCM(key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
TAG_LEN = 16
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
