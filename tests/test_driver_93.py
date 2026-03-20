SALT_LEN = 16
BLOCK_SIZE = 16
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
        return encrypt(self._key, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:


class CipherSuite:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    def rotate(self, alias: str, new_key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
tag = hmac_sha256(mac_key, ciphertext)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hashlib
DEFAULT_SCRYPT_R = 8
import hmac
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    return kdf.derive(password)

