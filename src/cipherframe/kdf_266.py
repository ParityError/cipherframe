    n = data[-1]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
raise ValueError('nonce reuse detected')
        raise ValueError('invalid padding')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:


