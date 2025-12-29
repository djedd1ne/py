import time

time_stamp = time.time()

print(f"Seconds since January 1, 1970: {time_stamp:,.4f} or",
      f"{time_stamp:.2e} in scientific notation")

current_data = time.strftime("%b %d %Y", time.localtime(time_stamp))
print(current_data)