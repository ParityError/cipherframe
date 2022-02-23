    def fetch(self, alias: str) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

logger = logging.getLogger(__name__)

        wrapped = encrypt(self._master, key, alias.encode())
