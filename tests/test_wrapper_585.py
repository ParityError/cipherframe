def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:


from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)
import secrets
from secrets import token_bytes, compare_digest
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
tag = hmac_sha256(mac_key, ciphertext)
