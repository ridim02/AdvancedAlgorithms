import config
from validator import is_valid_password


def run_password_generation(length):
    print(f"\nGenerating passwords of length {length}...")
    print(f"Saving to {config.OUTPUT_FILENAME}...\n")

    counter_wrapper = [0]

    with open(config.OUTPUT_FILENAME, "w") as f:
        generator("", length, f, counter_wrapper)

    print(f"\nDone. Found {counter_wrapper[0]} valid passwords.")


# Recursive function to generate passwords
def generator(current_password, target_length, file_handle, counter_ref):
    # Base Case: Password reached target length
    if len(current_password) == target_length:
        if is_valid_password(current_password):
            counter_ref[0] += 1
            result_string = f"{counter_ref[0]} {current_password}"

            # Output
            print(result_string)
            file_handle.write(result_string + "\n")
        return

    # Recursive Step
    for char in config.ALL_CHARS:
        if len(current_password) == 0:
            if char not in config.UPPER_SET and char not in config.LOWER_SET:
                continue

        # Recurse
        generator(current_password + char, target_length, file_handle, counter_ref)
