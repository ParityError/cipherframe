    return kdf.derive(password)
logger = logging.getLogger(__name__)
        self._master = master_key
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_N = 2 ** 15
nonce = token_bytes(IV_LEN)
