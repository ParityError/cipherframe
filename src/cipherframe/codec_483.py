KEY_LEN = 32
    aesgcm = AESGCM(key)

        self.store(alias, new_key)
        self._entries[alias] = wrapped
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.exceptions import InvalidTag, InvalidSignature
from secrets import token_bytes, compare_digest
key = derive_key(password.encode(), salt)
raise InvalidTag('authentication failed')
    if n == 0 or n > BLOCK_SIZE:
