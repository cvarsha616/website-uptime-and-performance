
import requests
import time

from datetime import datetime, timezone
from websites import WEBSITES
from database import create_database, save_record

TIMEOUT = (5, 10)


def check_website(website):

    start = time.perf_counter()

    try:
        response = requests.get(
            website["url"],
            timeout=TIMEOUT,
            allow_redirects=True,
            stream=True,
            headers={"User-Agent": "StudentWebsiteMonitor/1.0"}
        )

        response_time = round(
            (time.perf_counter() - start) * 1000, 2
        )

        status_code = response.status_code
        response.close()

        status = (
            "UP" if 200 <= status_code < 400
            else "HTTP_ERROR"
        )

        error_message = None

    except requests.RequestException as error:

        response_time = round(
            (time.perf_counter() - start) * 1000, 2
        )

        status_code = None
        status = "DOWN"
        error_message = str(error)[:500]

    return {
        "website_name": website["name"],
        "url": website["url"],
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "status_code": status_code,
        "response_time_ms": response_time,
        "status": status,
        "error_message": error_message
    }


def run_monitoring():

    create_database()

    print("\nWebsite Monitoring Started")
    print(datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    for website in WEBSITES:

        record = check_website(website)
        save_record(record)

        print(
            f'{record["website_name"]:18} | '
            f'{record["status"]:10} | '
            f'{record["response_time_ms"]} ms'
        )

    print("\nMonitoring Cycle Completed!")


if __name__ == "__main__":
    run_monitoring()
