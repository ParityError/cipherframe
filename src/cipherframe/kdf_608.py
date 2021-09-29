def fingerprint(public_key: bytes) -> str:
DEFAULT_SCRYPT_R = 8

        raise InvalidSignature('mac mismatch')
    return kdf.derive(password)
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_N = 2 ** 15
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
TAG_LEN = 16

def pkcs7_unpad(data: bytes) -> bytes:
class KeyStore:

        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
