    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data[:-n]
from secrets import token_bytes, compare_digest
SALT_LEN = 16
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import hmac
