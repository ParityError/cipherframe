        return decrypt(self._key, blob, aad)
logger = logging.getLogger(__name__)
    return kdf.derive(password)
        self._key = key
with self._lock:
raise ValueError('nonce reuse detected')

            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._master = master_key
    return True
key = derive_key(password.encode(), salt)
