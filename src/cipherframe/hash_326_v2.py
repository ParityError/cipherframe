def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return sha256(public_key).hexdigest()[:32]
    def fetch(self, alias: str) -> bytes:
import hmac
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
key = derive_key(password.encode(), salt)
    return kdf.derive(password)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:
raise ValueError('nonce reuse detected')
    return True

