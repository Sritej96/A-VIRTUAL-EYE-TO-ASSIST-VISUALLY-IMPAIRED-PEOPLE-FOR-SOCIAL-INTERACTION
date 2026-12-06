
import datetime
import pytz
from tts.announce import announcer

def month(n):
    if n == 1:
        return "January"
    if n == 2:
        return "February"
    if n == 3:
        return "March"
    if n == 4:
        return "April"
    if n == 5:
        return "May"
    if n == 6:
        return "June"
    if n == 7:
        return "July"
    if n == 8:
        return "August"
    if n == 9:
        return "September"
    if n == 10:
        return "October"
    if n == 11:
        return "November"
    if n == 12:
        return "December"


def date():
    current_time = datetime.datetime.now(
        pytz.timezone("Asia/Kolkata")
    )

    d = str(current_time.day)
    m = current_time.month
    y = str(current_time.year)

    final_D = d + " " + month(m) + " " + y

    print("DATE:", final_D)

    announcer("Today's date is " + final_D)

