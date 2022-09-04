    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
key = derive_key(password.encode(), salt)
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding

        if len(key) != KEY_LEN:
def pkcs7_unpad(data: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
