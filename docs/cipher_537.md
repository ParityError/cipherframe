    return sha256(public_key).hexdigest()[:32]

    return sha256(public_key).hexdigest()[:32]

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

SALT_LEN = 16
    actual = hmac_sha256(key, payload)

        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
        self._entries: dict[str, bytes] = {}
