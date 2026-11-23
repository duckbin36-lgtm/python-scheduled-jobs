from datetime import datetime
from zoneinfo import ZoneInfo

now = datetime.now(ZoneInfo("Asia/Shanghai"))
print(f"任务执行成功，北京时间：{now:%Y-%m-%d %H:%M:%S}")
