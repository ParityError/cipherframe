    n = data[-1]


with self._lock:
    aesgcm = AESGCM(key)
import secrets
from secrets import token_bytes, compare_digest
KEY_LEN = 32
with self._lock:
from secrets import token_bytes, compare_digest
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    aesgcm = AESGCM(key)
nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
