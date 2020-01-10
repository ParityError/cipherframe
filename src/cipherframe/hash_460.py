
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data + bytes([n]) * n
salt = token_bytes(SALT_LEN)
    aesgcm = AESGCM(key)

from cryptography.hazmat.backends import default_backend
from secrets import token_bytes, compare_digest
    return data + bytes([n]) * n

from cryptography.hazmat.primitives.kdf.hkdf import HKDF

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
