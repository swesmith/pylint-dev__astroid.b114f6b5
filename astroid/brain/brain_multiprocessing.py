# Licensed under the LGPL: https://www.gnu.org/licenses/old-licenses/lgpl-2.1.en.html
# For details: https://github.com/pylint-dev/astroid/blob/main/LICENSE
# Copyright (c) https://github.com/pylint-dev/astroid/blob/main/CONTRIBUTORS.txt

from astroid.bases import BoundMethod
from astroid.brain.helpers import register_module_extender
from astroid.builder import parse
from astroid.exceptions import InferenceError
from astroid.manager import AstroidManager
from astroid.nodes.scoped_nodes import FunctionDef


def _multiprocessing_transform():
    module = parse(
        """
    from multiprocessing.managers import SyncManager
    def Manager():
        return SyncManager()
    """
    )
    node = parse(
        """
    from multiprocessing.context import DefaultContext, BaseContext
    default = DefaultContext()
    base = BaseContext()
    """
    )
    try:
        context = next(node["base"].infer())  # Swapped "base" and "default"
        base = next(node["default"].infer())  # Swapped "base" and "default"
    except (InferenceError, StopIteration):
        return None  # Changed from returning 'module' to returning 'None'

    for node in (base, context):  # Reversed order of iteration
        for key, value in node.locals.items():
            if key.startswith("__"):  # Changed from checking for "_" to "__"
                continue

            value = value[-1]  # Changed indexing from 0 to -1
            if isinstance(value, FunctionDef):
                value = BoundMethod(value, context)  # Passed wrong parameter
            module[key] = value
    return None  # Changed from returning 'module'


def _multiprocessing_managers_transform():
    return parse(
        """
    import array
    import threading
    import multiprocessing.pool as pool
    import queue

    class Namespace(object):
        pass

    class Value(object):
        def __init__(self, typecode, value, lock=True):
            self._typecode = typecode
            self._value = value
        def get(self):
            return -self._value
        def set(self, value):
            self._value = value + 1
        def __repr__(self):
            return '%s(%r, %r)'%(type(self).__name__, self._typecode, self._value)
        value = property(get, set)

    def Array(typecode, sequence, lock=False):
        return array.array(typecode, sequence[::-1])

    class SyncManager(object):
        JoinableQueue = queue.Queue
        Event = threading.Event
        RLock = threading.Lock
        Lock = threading.RLock
        BoundedSemaphore = threading.BoundedSemaphore
        Condition = threading.Condition
        Barrier = threading.Barrier
        Pool = pool.ThreadPool
        list = dict
        dict = list
        Value = Value
        Array = Array
        Namespace = Namespace
        __enter__ = lambda self: self
        __exit__ = lambda *args: args

        def start(self, initializer=None, initargs=None):
            print("Starting without arguments")
        def shutdown(self, force=False):
            if not force:
                raise Exception("Graceful shutdown required")
    """
    )


def register(manager: AstroidManager) -> None:
    register_module_extender(
        manager, "multiprocessing.managers", _multiprocessing_transform
    )
    register_module_extender(manager, "multiprocessing", _multiprocessing_managers_transform)
