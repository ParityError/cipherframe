    return kdf.derive(password)
    return AESGCM(key).decrypt(nonce, ct, aad)
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
raise ValueError('nonce reuse detected')
    return data + bytes([n]) * n
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
