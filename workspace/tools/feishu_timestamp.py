#!/usr/bin/env python3
"""
飞书时间戳转换工具
飞书任务的时间是毫秒级时间戳（13位）
"""

from datetime import datetime, timezone, timedelta

def feishu_timestamp_to_datetime(timestamp_ms: int) -> datetime:
    """将飞书毫秒时间戳转换为datetime对象"""
    return datetime.fromtimestamp(timestamp_ms / 1000, tz=timezone(timedelta(hours=8)))

def format_friendly(timestamp_ms: int) -> str:
    """转换为友好可读的时间格式"""
    dt = feishu_timestamp_to_datetime(timestamp_ms)
    now = datetime.now(timezone(timedelta(hours=8)))
    
    delta = now - dt
    
    if delta.days == 0:
        return "今天"
    elif delta.days == 1:
        return "昨天"
    elif delta.days == -1:
        return "明天"
    elif delta.days > 0:
        return f"{delta.days}天前"
    elif delta.days < 0:
        return f"{-delta.days}天后"
    else:
        return dt.strftime("%Y-%m-%d %H:%M")

def datetime_to_feishu_timestamp(dt: datetime) -> int:
    """将datetime对象转换为飞书毫秒时间戳"""
    return int(dt.timestamp() * 1000)

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        # 命令行传入时间戳
        ts = int(sys.argv[1])
        print(f"时间戳: {ts}")
        print(f"转换结果: {feishu_timestamp_to_datetime(ts).strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"友好显示: {format_friendly(ts)}")
    else:
        # 演示
        print("=== 飞书时间戳转换工具 ===\n")
        
        # 当前时间（2026-03-09 20:44:00）
        now_ts = 1773144240000
        print(f"当前时间戳: {now_ts}")
        print(f"当前时间: {feishu_timestamp_to_datetime(now_ts)}")
        
        print("\n示例任务时间戳转换：")
        
        examples = [
            1772668800000,  # 和wendy对齐细则
            1773100800000,  # 多对话子agent模式
            1773223200000,  # 第一季度的任务表
            1773050400000,  # 完善其他奖惩措施
        ]
        
        for ts in examples:
            print(f"  {ts} -> {feishu_timestamp_to_datetime(ts).strftime('%Y-%m-%d')} ({format_friendly(ts)})")
