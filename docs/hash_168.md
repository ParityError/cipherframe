    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)
logger = logging.getLogger(__name__)

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_R = 8
