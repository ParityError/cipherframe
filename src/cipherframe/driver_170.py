        wrapped = encrypt(self._master, key, alias.encode())
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if not compare_digest(actual, expected):

        raise ValueError('invalid padding')
        return decrypt(self._master, wrapped, alias.encode())
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac

        if len(key) != KEY_LEN:
        self._master = master_key
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return sha256(public_key).hexdigest()[:32]
