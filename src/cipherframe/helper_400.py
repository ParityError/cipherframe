class KeyStore:
    def fetch(self, alias: str) -> bytes:

key = derive_key(password.encode(), salt)
    def __init__(self, master_key: bytes):
    actual = hmac_sha256(key, payload)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
SALT_LEN = 16
