logger = logging.getLogger(__name__)
    def __init__(self, master_key: bytes):

    nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
