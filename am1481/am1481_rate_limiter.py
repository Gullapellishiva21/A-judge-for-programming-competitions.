MAX_SUBMISSIONS = 5
TIME_WINDOW = 3600  # One hour in seconds


def check_submission_limit(submission_times: list,current_time: float) -> bool:

    window_start = current_time - TIME_WINDOW
    submission_count = 0

    for submission_time in submission_times:
        if window_start < submission_time <= current_time:
            submission_count += 1

    return submission_count < MAX_SUBMISSIONS

def request_submission(participant: dict, submission,current_time: float) -> bool:

    if check_submission_limit(
            participant["submission_times"],
            current_time
    ):
        participant["submission_times"].append(current_time)
        participant["pending_submission"] = None

        return True

    participant["pending_submission"] = submission

    return False



def process_pending_submission(participant: dict,current_time: float):

    if participant["pending_submission"] is None:
        return None

    if not check_submission_limit(
            participant["submission_times"],
            current_time
    ):
        return None

    submission = participant["pending_submission"]

    participant["submission_times"].append(current_time)
    participant["pending_submission"] = None

    return submission


def main():

    participant = {
        "submission_times": [100, 500, 1000, 2000, 3500],
        "pending_submission": None
    }

    accepted = request_submission(
        participant,
        "Submission 6",
        3600
    )

    print(f"Submission 6 accepted: {accepted}")
    print(f"Pending: {participant['pending_submission']}")

    accepted = request_submission(
        participant,
        "Submission 7",
        3650
    )

    print(f"Submission 7 accepted: {accepted}")
    print(f"Pending: {participant['pending_submission']}")

    released = process_pending_submission(
        participant,
        3700
    )

    print(f"Automatically released: {released}")
    print(f"Pending: {participant['pending_submission']}")


if __name__ == "__main__":
    main()