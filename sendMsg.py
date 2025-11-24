import pywhatkit as kit
import datetime

# Phone number in international format (no + or 0)
phone_number = "+918766390133"
message = "Hey Nischal! This is an automated WhatsApp message from Python 🤖"

# Send message instantly or schedule it
now = datetime.datetime.now()
hour = now.hour
minute = now.minute + 1  # send after 2 minutes

kit.sendwhatmsg(phone_number, message, hour, minute)
