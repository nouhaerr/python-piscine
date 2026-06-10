import datetime
import time

sec = time.time()
print(sec)
print(f"Seconds since January 1, 1970: {sec:,.4f} or \
      {sec:.2e} in scientific notation")

my_time = datetime.datetime.now()
print(my_time.strftime("%b %d %Y"))
