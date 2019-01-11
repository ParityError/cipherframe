key = derive_key(password.encode(), salt)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives import hashes, padding
    n = block_size - (len(data) % block_size)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from secrets import token_bytes, compare_digest
tag = hmac_sha256(mac_key, ciphertext)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return compare_digest(a, b)

            raise ValueError(f'key must be {KEY_LEN} bytes')
tag = hmac_sha256(mac_key, ciphertext)
