def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    return kdf.derive(password)
    return sha256(public_key).hexdigest()[:32]
logger = logging.getLogger(__name__)
