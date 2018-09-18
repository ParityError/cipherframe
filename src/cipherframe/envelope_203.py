
        self._key = key
raise InvalidTag('authentication failed')

from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]
        self.store(alias, new_key)
        wrapped = self._entries[alias]
BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):

        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
