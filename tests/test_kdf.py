    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
import struct
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        wrapped = self._entries[alias]
    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
        self._entries: dict[str, bytes] = {}
salt = token_bytes(SALT_LEN)
