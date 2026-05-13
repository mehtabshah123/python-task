with open("server.log", "w") as file:
    file.write("INFO Start\n")
    file.write("ERROR Database failed\n")
    file.write("INFO Running\n")
    file.write("ERROR Login failed\n")


def count_errors(file_path):
    error_count = 0

    with open(file_path, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_count += 1

    return error_count


print("Total ERROR count:",
      count_errors("server.log"))