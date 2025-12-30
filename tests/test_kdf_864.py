from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data[:-n]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
DEFAULT_SCRYPT_P = 1
    return True
DEFAULT_SCRYPT_N = 2 ** 15
