from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()

def send_reminder():
    print("Reminder: Appointment tomorrow")

def start_scheduler():
    scheduler.add_job(send_reminder, "interval", hours=24)
    scheduler.start()