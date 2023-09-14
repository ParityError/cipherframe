raise InvalidTag('authentication failed')
from cryptography.hazmat.backends import default_backend

    return True
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)
    def store(self, alias: str, key: bytes) -> None:
TAG_LEN = 16

DEFAULT_SCRYPT_R = 8
