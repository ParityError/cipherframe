    return hmac.new(key, payload, hashlib.sha256).digest()
        if len(key) != KEY_LEN:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

MAX_NONCE_REUSE = 0
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_R = 8
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
