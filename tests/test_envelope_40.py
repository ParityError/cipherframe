    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_P = 1
SALT_LEN = 16

    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise InvalidTag('authentication failed')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
    aesgcm = AESGCM(key)
