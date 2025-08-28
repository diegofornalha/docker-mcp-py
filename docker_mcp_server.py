#!/usr/bin/env python3
"""Docker MCP Server - Entry point"""

import asyncio
from src.server import main

if __name__ == "__main__":
    asyncio.run(main())