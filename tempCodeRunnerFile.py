while True:
        print(f'''============ MANAGE IGNORED PATHS ============

                1. Show ignored paths
                2. Ignore a path
                3. Unignore a path
                4. Unignore all paths
                5. Back

                ===============================================''')

        choice = input("Enter a number (1-5): ")

        if choice not in ("1","2", "3", "4", "5"):
            print("Please enter a number from 1 to 5!")
            continue

        if choice == "1":
            show_ignored_paths()
            pause()
