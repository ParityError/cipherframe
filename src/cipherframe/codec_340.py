        self.store(alias, new_key)
class CipherSuite:
key = derive_key(password.encode(), salt)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MIN_PBKDF2_ITERATIONS = 480_000
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._master, wrapped, alias.encode())


    return hmac.new(key, payload, hashlib.sha256).digest()
        raise InvalidSignature('mac mismatch')
