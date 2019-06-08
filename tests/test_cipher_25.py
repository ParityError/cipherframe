tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class CipherSuite:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
