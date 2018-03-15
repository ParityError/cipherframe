        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
import hashlib
nonce = token_bytes(IV_LEN)
