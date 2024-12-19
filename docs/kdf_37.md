tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_N = 2 ** 15
class KeyStore:
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)

DEFAULT_SCRYPT_N = 2 ** 15
    if n == 0 or n > BLOCK_SIZE:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
