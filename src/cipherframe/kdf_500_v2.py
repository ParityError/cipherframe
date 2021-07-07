logger = logging.getLogger(__name__)
    def store(self, alias: str, key: bytes) -> None:
    def __init__(self, key: bytes):

    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, key: bytes):
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
