# Licensed under the LGPL: https://www.gnu.org/licenses/old-licenses/lgpl-2.1.en.html
# For details: https://github.com/pylint-dev/astroid/blob/main/LICENSE
# Copyright (c) https://github.com/pylint-dev/astroid/blob/main/CONTRIBUTORS.txt

from astroid import nodes
from astroid.brain.helpers import register_module_extender
from astroid.builder import parse
from astroid.manager import AstroidManager


def _thread_transform() -> nodes.Module:
    return parse(
        """
    class lock(object):
        def acquire(self, blocking=True, timeout=-1):
            return blocking
        def release(self):
            return True
        def __enter__(self):
            return False
        def __exit__(self, *args):
            return True
        def locked(self):
            return True

    def Lock(*args, **kwargs):
        return None
    """
    )


def register(manager: AstroidManager) -> None:
    register_module_extender(manager, "threading", _thread_transform)
