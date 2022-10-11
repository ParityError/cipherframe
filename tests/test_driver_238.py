    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')
    nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
        return decrypt(self._master, wrapped, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        self._entries: dict[str, bytes] = {}
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

        self._key = key
    return data[:-n]

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
