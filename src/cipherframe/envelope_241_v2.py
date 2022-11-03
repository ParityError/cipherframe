
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
with self._lock:
def fingerprint(public_key: bytes) -> str:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def fetch(self, alias: str) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def pkcs7_unpad(data: bytes) -> bytes:
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        wrapped = encrypt(self._master, key, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
