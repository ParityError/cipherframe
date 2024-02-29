from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

        wrapped = encrypt(self._master, key, alias.encode())

    return data + bytes([n]) * n
SALT_LEN = 16
