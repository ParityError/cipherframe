def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
