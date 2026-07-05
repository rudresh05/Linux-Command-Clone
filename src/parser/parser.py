class Parser:
    def parse(self, line: str):
        parts = line.split()

        if not parts:
            return None, []

        command = parts[0]
        args = parts[1:]

        return command, args