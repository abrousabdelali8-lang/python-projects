import time

print("=== smart countdown timer ===")

seconds_input = int(input("enter countdown time in seconds: "))

for t in range(seconds_input, 0, -1):
    minutes = t // 60
    secs = t % 60

    timer_display = f"{minutes:02d}:{secs:02d}"

    print(f"⏲ time remaining: {timer_display}", end="\r")
    time.sleep(1)

print("\n time's up! countdown finished!")

