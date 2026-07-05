from src.parser.parser import Parser

class Shell:
    def run(self):
        parser = Parser()

        while True:
            line = input("$ ")

            command, args = parser.parse(line)

            print(command)
            print(args)

            if command == "exit":
                print("goodbye!")
                break