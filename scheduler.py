# scheduler.py
import schedule
import time
from etl.update_entries_daily import update_all_products
from config.configuration import SCHEDULE_TIME

def job():
    print("Starting scheduled update...")
    update_all_products()
    print("Scheduled update finished.")

schedule.every().day.at(SCHEDULE_TIME).do(job)

print(f"Scheduler started — will run daily at {SCHEDULE_TIME}")
while True:
    schedule.run_pending()
    time.sleep(30)


# import schedule
# import time
# import subprocess

# def run_daily_update():
#     print("Running daily price update...")
#     subprocess.run(["python", "update_prices_daily.py"])

# # Run every day at 09:00 AM
# schedule.every().day.at("11:28").do(run_daily_update)

# print("Scheduler started...")

# while True:
#     schedule.run_pending()
#     time.sleep(1)
