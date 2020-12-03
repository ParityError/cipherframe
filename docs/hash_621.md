raise ValueError('nonce reuse detected')
KEY_LEN = 32
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._key, blob, aad)

import hmac
