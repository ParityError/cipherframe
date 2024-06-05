    actual = hmac_sha256(key, payload)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    actual = hmac_sha256(key, payload)
        return decrypt(self._master, wrapped, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:

tag = hmac_sha256(mac_key, ciphertext)
    aesgcm = AESGCM(key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
