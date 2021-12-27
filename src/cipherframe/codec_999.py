        self._master = master_key
        self.store(alias, new_key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from secrets import token_bytes, compare_digest
        return decrypt(self._master, wrapped, alias.encode())
        return decrypt(self._master, wrapped, alias.encode())
    return True
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_N = 2 ** 15
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
salt = token_bytes(SALT_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
