import random
import argparse
from datetime import datetime, timedelta

LEVELS = ["INFO", "WARNING", "ERROR"]

ACTIONS = [
    "LOGIN",
    "LOGOUT",
    "PAYMENT",
    "PAYMENT_FAIL",
    "SEARCH",
    "DOWNLOAD",
    "UPLOAD",
    "DELETE_ACCOUNT",
    "API_CALL",
    "TIMEOUT",
    "PASSWORD_RESET"
]

MALFORMED_LINES = [
    "BROKEN LOG ENTRY",
    "[2026-05-01] MISSING DATA",
    "UserID=nope",
    "ERROR ERROR ERROR",
    "[bad_timestamp] INFO UserID=?? Action=",
    ""
]


def generate_timestamp(start_date, max_days=30):
    random_seconds = random.randint(0, max_days * 24 * 60 * 60)
    timestamp = start_date + timedelta(seconds=random_seconds)
    return timestamp.strftime("%Y-%m-%d %H:%M:%S")


def choose_level(error_rate):
    roll = random.random()

    if roll < error_rate:
        return "ERROR"
    elif roll < error_rate + 0.15:
        return "WARNING"
    else:
        return "INFO"


def choose_user():
    """
    Simulate realistic traffic:
    Some users are much more active than others.
    """

    heavy_users = [1, 2, 3, 4, 5]

    if random.random() < 0.30:
        return random.choice(heavy_users)

    return random.randint(6, 1000)


def choose_action(level):
    if level == "ERROR":
        return random.choice([
            "PAYMENT_FAIL",
            "TIMEOUT",
            "API_FAIL",
            "AUTH_FAIL"
        ])

    return random.choice(ACTIONS)


def generate_log_line(start_date, error_rate):
    timestamp = generate_timestamp(start_date)
    level = choose_level(error_rate)
    user_id = choose_user()
    action = choose_action(level)

    return f"[{timestamp}] {level} UserID={user_id} Action={action}"


def main():
    parser = argparse.ArgumentParser(description="Generate synthetic log files.")

    parser.add_argument(
        "--lines",
        type=int,
        default=100000,
        help="Number of log lines to generate"
    )

    parser.add_argument(
        "--output",
        type=str,
        default="data/sample.log",
        help="Output log filename"
    )

    parser.add_argument(
        "--error-rate",
        type=float,
        default=0.05,
        help="Percentage of ERROR logs (0.0 - 1.0)"
    )

    parser.add_argument(
        "--malformed-rate",
        type=float,
        default=0.01,
        help="Percentage of malformed log entries (0.0 - 1.0)"
    )

    args = parser.parse_args()

    start_date = datetime(2026, 5, 1)

    with open(args.output, "w") as file:

        for _ in range(args.lines):

            # Generate malformed line
            if random.random() < args.malformed_rate:
                file.write(random.choice(MALFORMED_LINES) + "\n")
                continue

            log_line = generate_log_line(
                start_date,
                args.error_rate
            )

            file.write(log_line + "\n")

    print(f"Generated {args.lines} log entries in '{args.output}'")


if __name__ == "__main__":
    main()