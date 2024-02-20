    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._master = master_key
    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)
nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
        raise ValueError('invalid padding')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
        wrapped = self._entries[alias]
