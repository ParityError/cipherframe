logger = logging.getLogger(__name__)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:


    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
BLOCK_SIZE = 16
        return decrypt(self._master, wrapped, alias.encode())

class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
