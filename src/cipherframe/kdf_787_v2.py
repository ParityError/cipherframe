
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
from cryptography.exceptions import InvalidTag, InvalidSignature

        self.store(alias, new_key)
TAG_LEN = 16
DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)
    return True
        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()

IV_LEN = 12
