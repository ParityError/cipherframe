def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise InvalidTag('authentication failed')


        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest


from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
