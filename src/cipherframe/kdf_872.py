    def __init__(self, master_key: bytes):


    return compare_digest(a, b)
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_P = 1
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
        if len(key) != KEY_LEN:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
raise ValueError('nonce reuse detected')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
