import struct

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:

    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = encrypt(self._master, key, alias.encode())
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]

nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
