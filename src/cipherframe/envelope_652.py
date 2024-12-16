nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):



def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data[:-n]

class KeyStore:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_R = 8
tag = hmac_sha256(mac_key, ciphertext)
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_P = 1
