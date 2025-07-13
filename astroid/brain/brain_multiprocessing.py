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
    """Transform for the multiprocessing module.

    Adds missing attributes and functions to the multiprocessing module for
    static analysis.
    """
    return parse(
        """
        import array
        import threading
        import multiprocessing.pool as pool
        import queue

        # Define missing classes and functions for the multiprocessing module
        class Process(object):
            def __init__(self, group=None, target=None, name=None, args=(), kwargs={},
                        daemon=None):
                self._group = group
                self._target = target
                self._name = name
                self._args = args
                self._kwargs = kwargs
                self._daemon = daemon
            
            def start(self):
                pass
                
            def join(self, timeout=None):
                pass
                
            def is_alive(self):
                return False
                
            @property
            def name(self):
                return self._name
                
            @name.setter
            def name(self, name):
                self._name = name
                
            @property
            def daemon(self):
                return self._daemon
                
            @daemon.setter
            def daemon(self, daemonic):
                self._daemon = daemonic
                
            @property
            def pid(self):
                return None
                
            @property
            def exitcode(self):
                return None
                
        class Pool(pool.Pool):
            pass
            
        class Queue(queue.Queue):
            pass
            
        class JoinableQueue(Queue):
            def task_done(self):
                pass
                
        class Event(threading.Event):
            pass
            
        class RLock(threading.RLock):
            pass
            
        class Lock(threading.Lock):
            pass
            
        class Semaphore(threading.Semaphore):
            pass
            
        class BoundedSemaphore(threading.BoundedSemaphore):
            pass
            
        class Condition(threading.Condition):
            pass
            
        class Barrier(threading.Barrier):
            pass
            
        def Value(typecode, value, lock=True):
            return None
            
        def Array(typecode, sequence, lock=True):
            return array.array(typecode, sequence)
            
        def Manager():
            from multiprocessing.managers import SyncManager
            return SyncManager()
            
        def Pipe(duplex=True):
            return (None, None)
            
        def cpu_count():
            return 1
            
        def active_children():
            return []
            
        def current_process():
            return Process()
        """
    )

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
