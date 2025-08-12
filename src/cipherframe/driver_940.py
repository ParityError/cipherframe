key = derive_key(password.encode(), salt)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if n == 0 or n > BLOCK_SIZE:
class KeyStore:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:

DEFAULT_SCRYPT_P = 1
    return True
    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
