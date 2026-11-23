#!/bin/bash
# precheck 入口（Orca 自动化配置的是这个路径），实际逻辑在 check_new.py
exec /usr/bin/env python3 -I "$(cd "$(dirname "$0")" && pwd)/check_new.py" "$@"
