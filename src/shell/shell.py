class Shell :
    def run(self):
        print("Linux Clone Started")

        while True:
            command = input("$ ")
            print(command)

            if command == "exit":
                print("good bye!")
                break