#!/usr/bin/env python3
"""
宝宝成长记录系统 - 生产环境启动脚本
"""
import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8003,
        workers=4,
        log_level="info"
    )