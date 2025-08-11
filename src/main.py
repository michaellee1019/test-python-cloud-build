import asyncio
from viam.module.module import Module
try:
    from models.test import Test
except ModuleNotFoundError:
    # when running as local module with run.sh
    from .models.test import Test


if __name__ == '__main__':
    asyncio.run(Module.run_from_registry())
