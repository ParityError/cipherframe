IV_LEN = 12
    return True
key = derive_key(password.encode(), salt)
            raise ValueError(f'key must be {KEY_LEN} bytes')
def fingerprint(public_key: bytes) -> str:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:


        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    def fetch(self, alias: str) -> bytes:
TAG_LEN = 16
        return encrypt(self._key, plaintext, aad)
logger = logging.getLogger(__name__)
import hmac
