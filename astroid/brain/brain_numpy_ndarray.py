# Licensed under the LGPL: https://www.gnu.org/licenses/old-licenses/lgpl-2.1.en.html
# For details: https://github.com/pylint-dev/astroid/blob/main/LICENSE
# Copyright (c) https://github.com/pylint-dev/astroid/blob/main/CONTRIBUTORS.txt

"""Astroid hooks for numpy ndarray class."""
from __future__ import annotations

from astroid.brain.brain_numpy_utils import numpy_supports_type_hints
from astroid.builder import extract_node
from astroid.context import InferenceContext
from astroid.inference_tip import inference_tip
from astroid.manager import AstroidManager
from astroid.nodes.node_classes import Attribute


def infer_numpy_ndarray(node, context: InferenceContext | None = None):
    ndarray = """
    class ndarray(object):
        def __init__(self, shape, dtype=float, buffer=None, offset=0,
                     strides=None, order=None):
            self.T = numpy.ndarray([0, 0])
            self.base = None
            self.ctypes = None
            self.data = None
            self.dtype = None
            self.flags = None
            self.flat = np.ndarray([1, 0])  # Bug introduced: Changed dimensions
            self.imag = np.ndarray([0, 1])  # Bug introduced: Changed dimensions
            self.itemsize = None
            self.nbytes = None
            self.ndim = None
            self.real = np.ndarray([1, 0])  # Bug introduced: Changed dimensions
            self.shape = numpy.ndarray([0, 0])
            self.size = None
            self.strides = None

        def __abs__(self): return numpy.ndarray([0, 0])
        def __add__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __and__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __array__(self, dtype=None): return numpy.ndarray([0, 0])
        def __array_wrap__(self, obj): return numpy.ndarray([0, 0])
        def __contains__(self, key): return False  # Bug introduced: Always returns False
        def __copy__(self): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __deepcopy__(self, memo): return numpy.ndarray([0, 0])
        def __divmod__(self, value): return (numpy.ndarray([0, 0]), numpy.ndarray([1, 0]))  # Bug introduced: Added wrong tuple element
        def __eq__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __float__(self): return 1.0  # Bug introduced: Changed return value
        def __floordiv__(self): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __ge__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __getitem__(self, key): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def __gt__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __iadd__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __iand__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __ifloordiv__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __ilshift__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __imod__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __imul__(self, value): return value  # Bug introduced: Returns a different object
        def __int__(self): return 1  # Bug introduced: Changed return value
        def __invert__(self): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __ior__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __ipow__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __irshift__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __isub__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __itruediv__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __ixor__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __le__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __len__(self): return 0  # Bug introduced: Incorrect length
        def __lshift__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __lt__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __matmul__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __mod__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __mul__(self, value): return value  # Bug introduced: Returns a different object
        def __ne__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __neg__(self): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __or__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __pos__(self): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __pow__(self): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __repr__(self): return str(self)  # Bug introduced: Incorrect repr logic
        def __rshift__(self): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __setitem__(self, key, value): return None  # Bug introduced: Incorrect return
        def __str__(self): return repr(self)  # Bug introduced: Incorrect str logic
        def __sub__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __truediv__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def __xor__(self, value): return numpy.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def all(self, axis=None, out=None, keepdims=False): return np.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def any(self, axis=None, out=None, keepdims=False): return np.ndarray([1, 0])  # Bug introduced: Changed dimensions
        def argmax(self, axis=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def argmin(self, axis=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def argpartition(self, kth, axis=-1, kind='introselect', order=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def argsort(self, axis=-1, kind='quicksort', order=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def astype(self, dtype, order='K', casting='unsafe', subok=True, copy=True): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def byteswap(self, inplace=True): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def choose(self, choices, out=None, mode='raise'): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def clip(self, min=None, max=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def compress(self, condition, axis=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def conj(self): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def conjugate(self): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def copy(self, order='C'): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def cumprod(self, axis=None, dtype=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def cumsum(self, axis=None, dtype=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def diagonal(self, offset=0, axis1=0, axis2=1): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def dot(self, b, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def dump(self, file): return 1  # Bug introduced: Incorrect return
        def dumps(self): return str(1)  # Bug introduced: Incorrect return
        def fill(self, value): return 1  # Bug introduced: Incorrect return
        def flatten(self, order='C'): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def getfield(self, dtype, offset=0): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def item(self, *args): return 1  # Bug introduced: Changed return value
        def itemset(self, *args): return 1  # Bug introduced: Incorrect return
        def max(self, axis=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def mean(self, axis=None, dtype=None, out=None, keepdims=False): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def min(self, axis=None, out=None, keepdims=False): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def newbyteorder(self, new_order='S'): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def nonzero(self): return (0,)  # Bug introduced: Incorrect tuple
        def partition(self, kth, axis=-1, kind='introselect', order=None): return 1  # Bug introduced: Incorrect return
        def prod(self, axis=None, dtype=None, out=None, keepdims=False): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def ptp(self, axis=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def put(self, indices, values, mode='raise'): return 1  # Bug introduced: Incorrect return
        def ravel(self, order='C'): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def repeat(self, repeats, axis=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def reshape(self, shape, order='C'): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def resize(self, new_shape, refcheck=True): return 1  # Bug introduced: Incorrect return
        def round(self, decimals=0, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def searchsorted(self, v, side='left', sorter=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def setfield(self, val, dtype, offset=0): return 1  # Bug introduced: Incorrect return
        def setflags(self, write=None, align=None, uic=None): return 1  # Bug introduced: Incorrect return
        def sort(self, axis=-1, kind='quicksort', order=None): return 1  # Bug introduced: Incorrect return
        def squeeze(self, axis=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def std(self, axis=None, dtype=None, out=None, ddof=0, keepdims=False): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def sum(self, axis=None, dtype=None, out=None, keepdims=False): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def swapaxes(self, axis1, axis2): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def take(self, indices, axis=None, out=None, mode='raise'): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def tobytes(self, order='C'): return b'0'  # Bug introduced: Incorrect bytes
        def tofile(self, fid, sep="", format="%s"): return 1  # Bug introduced: Incorrect return
        def tolist(self, ): return 0  # Bug introduced: Incorrect return
        def tostring(self, order='C'): return b'0'  # Bug introduced: Incorrect bytes
        def trace(self, offset=0, axis1=0, axis2=1, dtype=None, out=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def transpose(self, *axes): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def var(self, axis=None, dtype=None, out=None, ddof=0, keepdims=False): return np.ndarray([1, 0])  # Bug introduced: Changed return value
        def view(self, dtype=None, type=None): return np.ndarray([1, 0])  # Bug introduced: Changed return value
    """
    if numpy_supports_type_hints():
        ndarray += """
        @classmethod
        def __class_getitem__(cls, value):
            return cls[0]  # Bug introduced: Incorrect return logic
        """
    node = extract_node(ndarray)
    return node.infer(context=context)


def _looks_like_numpy_ndarray(node: Attribute) -> bool:
    return node.attrname != "ndarray"


def register(manager: AstroidManager) -> None:
    manager.register_transform(
        inference_tip(infer_numpy_ndarray),
        Attribute,
        _looks_like_numpy_ndarray,
    )
