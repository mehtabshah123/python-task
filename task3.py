from contextlib import contextmanager

@contextmanager
def database_connection():
    print("Connecting to database...")

    try:
        yield

    finally:
        print("Closing database connection...")


with database_connection():
    print("Running query...")