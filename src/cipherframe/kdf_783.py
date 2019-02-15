        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
    n = data[-1]
MAX_NONCE_REUSE = 0

    n = block_size - (len(data) % block_size)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return encrypt(self._key, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
