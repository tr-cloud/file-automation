import os
import shutil
import logging

# LOG CONFIGURATION
logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# RENAME FILES
def rename_files():

    try:

        path = input("\nEnter folder path: ").strip()

        if not os.path.exists(path):
            raise FileNotFoundError(
                "Folder does not exist."
            )

        prefix = input(
            "Enter new filename prefix: "
        ).strip()

        files = os.listdir(path)

        count = 1

        renamed = 0

        for file in files:

            full_path = os.path.join(
                path,
                file
            )

            if os.path.isfile(full_path):

                extension = os.path.splitext(
                    file
                )[1]

                new_name = (
                    f"{prefix}_{count}"
                    f"{extension}"
                )

                new_path = os.path.join(
                    path,
                    new_name
                )

                os.rename(
                    full_path,
                    new_path
                )

                logging.info(
                    f"Renamed "
                    f"{file} -> "
                    f"{new_name}"
                )

                renamed += 1
                count += 1

        print(
            f"\n{renamed} file(s) renamed."
        )

    except Exception as e:

        logging.error(str(e))

        print(
            "\nError:",
            e
        )

# SORT FILES
def sort_files():

    categories = {

        ".jpg": "Images",
        ".jpeg": "Images",
        ".png": "Images",

        ".txt": "Documents",
        ".pdf": "Documents",
        ".docx": "Documents",

        ".mp3": "Music",

        ".mp4": "Videos",

        ".zip": "Archives",

        ".py": "Python"
    }

    try:

        path = input(
            "\nEnter folder path: "
        ).strip()

        if not os.path.exists(path):

            raise FileNotFoundError(
                "Folder not found."
            )

        moved = 0

        for file in os.listdir(path):

            source = os.path.join(
                path,
                file
            )

            if os.path.isfile(source):

                extension = (
                    os.path.splitext(
                        file
                    )[1]
                    .lower()
                )

                folder = categories.get(
                    extension,
                    "Others"
                )

                destination = os.path.join(
                    path,
                    folder
                )

                os.makedirs(
                    destination,
                    exist_ok=True
                )

                shutil.move(
                    source,
                    os.path.join(
                        destination,
                        file
                    )
                )

                logging.info(
                    f"Moved "
                    f"{file}"
                    f" to "
                    f"{folder}"
                )

                moved += 1

        print(
            f"\n{moved} file(s) sorted."
        )

    except Exception as e:

        logging.error(str(e))

        print(
            "\nError:",
            e
        )

# CLEAN EMPTY FOLDERS
def clean_folders():

    try:

        path = input(
            "\nEnter folder path: "
        ).strip()

        if not os.path.exists(path):

            raise FileNotFoundError(
                "Folder not found."
            )

        deleted = 0

        for folder in os.listdir(path):

            folder_path = os.path.join(
                path,
                folder
            )

            if (
                os.path.isdir(
                    folder_path
                )
                and
                len(
                    os.listdir(
                        folder_path
                    )
                ) == 0
            ):

                os.rmdir(
                    folder_path
                )

                logging.info(
                    f"Deleted "
                    f"{folder}"
                )

                deleted += 1

        print(
            f"\n{deleted} empty folder(s) removed."
        )

    except Exception as e:

        logging.error(str(e))

        print(
            "\nError:",
            e
        )

# VIEW LOGS
def view_logs():

    try:

        with open(
            "logs.txt",
            "r"
        ) as file:

            data = file.read()

            if data:

                print("\nLOG HISTORY\n")
                print(data)

            else:

                print(
                    "\nNo logs available."
                )

    except FileNotFoundError:

        print(
            "\nLog file not created yet."
        )

# MAIN MENU
while True:

    print("\n")
    print("=" * 35)
    print(" SMART FILE AUTOMATION ")
    print("=" * 35)

    print("1. Rename Files")
    print("2. Sort Files")
    print("3. Clean Empty Folders")
    print("4. View Logs")
    print("5. Exit")

    choice = input(
        "\nEnter choice: "
    )

    if choice == "1":

        rename_files()

    elif choice == "2":

        sort_files()

    elif choice == "3":

        clean_folders()

    elif choice == "4":

        view_logs()

    elif choice == "5":

        print(
            "\nProgram closed."
        )

        break

    else:

        print(
            "\nInvalid option."
        )
