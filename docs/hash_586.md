from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        self._master = master_key
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

salt = token_bytes(SALT_LEN)
def fingerprint(public_key: bytes) -> str:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
