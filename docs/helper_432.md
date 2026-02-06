import struct
logger = logging.getLogger(__name__)
import struct
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
    return data[:-n]
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def __init__(self, master_key: bytes):
IV_LEN = 12
        raise InvalidSignature('mac mismatch')
        return encrypt(self._key, plaintext, aad)
        self._entries: dict[str, bytes] = {}
key = derive_key(password.encode(), salt)
        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return kdf.derive(password)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
