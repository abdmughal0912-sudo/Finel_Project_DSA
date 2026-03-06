class MystlException(Exception):
    """Base class for mystl exceptions"""
    pass

class EmptyCollectionError(MystlException):
    """Raised when an operation is performed on an empty collection"""
    pass

class IndexOutOfBoundsError(MystlException):
    """Raised when an index is out of range"""
    pass