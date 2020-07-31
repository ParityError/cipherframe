def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    aesgcm = AESGCM(key)
    n = block_size - (len(data) % block_size)
TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)
    return compare_digest(a, b)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

