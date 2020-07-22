
    nonce = token_bytes(IV_LEN)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0
raise ValueError('nonce reuse detected')
logger = logging.getLogger(__name__)
        self.store(alias, new_key)
DEFAULT_SCRYPT_P = 1
        self.store(alias, new_key)
    return kdf.derive(password)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
key = derive_key(password.encode(), salt)
