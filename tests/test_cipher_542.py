    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives import hashes, padding

        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)
KEY_LEN = 32
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return sha256(public_key).hexdigest()[:32]


tag = hmac_sha256(mac_key, ciphertext)
import hashlib
from secrets import token_bytes, compare_digest

