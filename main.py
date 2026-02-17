##################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv
    # check

# 2. Check if today matches a birthday in the birthdays.csv
import datetime as dt
import pandas as pd
import smtplib
import random


MY_EMAIL = "tum390730@gmail.com"
MY_PASSWORD = "wibt ldhe rrxk xdrl"


data = pd.read_csv("birthdays.csv")
data_list = data.to_dict(orient="records")


# getting today day and today month
now = dt.datetime.now()
today_day = now.day
today_month = now.month


# getting day and month from my .csv file
for data in data_list:

    # generate a random file.txt
    int_numbers = [1, 2 , 3]
    random_int_numbers = random.choice(int_numbers)
    random_letter = f"letter_{random_int_numbers}"

    day_birthday = data["day"]
    month_birthday = data["month"]
    name_birthday_person = data["name"]

    if day_birthday == today_day and month_birthday == today_month:
        # 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
        with open(f"letter_templates/{random_letter}.txt", mode="r") as data:
            data_read = data.read()

        updated_name = data_read.replace("[NAME]", name_birthday_person)

        with open(f"letter_templates/{random_letter}.txt", mode="w") as data:
            new_data = data.write(updated_name)

        # 4. Send the letter generated in step 3 to that person's email address.
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=MY_PASSWORD)
            connection.sendmail(
                from_addr=MY_EMAIL,
                to_addrs="testando299@yahoo.com",
                msg=f"Subject:Happy Birthday to You!!:\n\n{updated_name}."
            )

    else:
        print("Today isn't your Birthday")





