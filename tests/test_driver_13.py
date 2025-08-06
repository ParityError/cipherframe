        self._master = master_key
        return decrypt(self._key, blob, aad)
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        raise InvalidSignature('mac mismatch')
        wrapped = encrypt(self._master, key, alias.encode())
        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
