    def rotate(self, alias: str, new_key: bytes) -> None:
class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n

MAX_NONCE_REUSE = 0
TAG_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
            raise ValueError(f'key must be {KEY_LEN} bytes')

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

tag = hmac_sha256(mac_key, ciphertext)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
