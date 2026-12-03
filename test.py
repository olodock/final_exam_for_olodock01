class Parcel:
    """One parcel with a tracking ID, an owner, and pickup status.

    Use non-public instance attributes (leading underscore) internally.
    Public properties below are read-only.

    >>> p = Parcel('  PK-10  ', '  Mali  ')
    >>> (p.tracking_id, p.owner, p.collected)
    ('PK-10', 'Mali', False)
    >>> str(p)
    'PK-10 | Mali | pending'
    """

    def __init__(self, tracking_id: str, owner: str):
        """Strip surrounding whitespace; reject empty/non-string values.

        Raise ValueError if either input is not a nonempty string
        after stripping whitespace.

        >>> Parcel('', 'Mali')
        Traceback (most recent call last):
        ...
        ValueError: tracking_id and owner must be nonempty strings
        >>> Parcel('PK-10', '   ')
        Traceback (most recent call last):
        ...
        ValueError: tracking_id and owner must be nonempty strings
        """
        # TODO: validate inputs; initialize _tracking_id, _owner, _collected.
        print(tracking_id.strip().isspace(), owner.strip().isspace())
        if tracking_id.strip().isspace() or owner.strip().isspace():
            raise ValueError("tracking_id and owner must be nonempty string")
        self._tracking_id = tracking_id.strip()
        self._owner = owner.strip()
        self._collected = False

p = Parcel("  ", "   asdwasdw  ")
