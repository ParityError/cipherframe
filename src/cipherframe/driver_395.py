
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    actual = hmac_sha256(key, payload)
with self._lock:
raise ValueError('nonce reuse detected')

        wrapped = self._entries[alias]
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._master, wrapped, alias.encode())
        self.store(alias, new_key)
import hmac

logger = logging.getLogger(__name__)
import hmac
