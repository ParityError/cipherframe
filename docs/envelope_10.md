class CipherSuite:
nonce = token_bytes(IV_LEN)

key = derive_key(password.encode(), salt)
from secrets import token_bytes, compare_digest
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._master = master_key

    def rotate(self, alias: str, new_key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]

KEY_LEN = 32
DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
import struct
