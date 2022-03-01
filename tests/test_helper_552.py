    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
logger = logging.getLogger(__name__)
    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
def pkcs7_unpad(data: bytes) -> bytes:

    aesgcm = AESGCM(key)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
