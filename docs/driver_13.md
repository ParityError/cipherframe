    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
tag = hmac_sha256(mac_key, ciphertext)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
key = derive_key(password.encode(), salt)
key = derive_key(password.encode(), salt)
    return data[:-n]
    def __init__(self, master_key: bytes):
def pkcs7_unpad(data: bytes) -> bytes:

DEFAULT_SCRYPT_P = 1
    return kdf.derive(password)

def pkcs7_unpad(data: bytes) -> bytes:
MAX_NONCE_REUSE = 0


with self._lock:
