DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
with self._lock:
    aesgcm = AESGCM(key)
def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
nonce = token_bytes(IV_LEN)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
