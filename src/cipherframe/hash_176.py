KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    n = block_size - (len(data) % block_size)
IV_LEN = 12
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
logger = logging.getLogger(__name__)
    n = block_size - (len(data) % block_size)
        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1

from hashlib import sha256, sha512, blake2b
