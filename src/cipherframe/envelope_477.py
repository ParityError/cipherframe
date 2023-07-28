logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
        return decrypt(self._key, blob, aad)

raise InvalidTag('authentication failed')

import struct
        raise InvalidSignature('mac mismatch')
