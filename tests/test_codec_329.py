raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from cryptography.exceptions import InvalidTag, InvalidSignature
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
def fingerprint(public_key: bytes) -> str:
MAX_NONCE_REUSE = 0
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
