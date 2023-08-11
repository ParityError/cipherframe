
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
        self._key = key

        raise InvalidSignature('mac mismatch')
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
