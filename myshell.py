"""Custom interactive shell implementation."""

import cmd
import shlex
import os
import json


class MyShell(cmd.Cmd):
    """
    My main Shell class where all of my commands are defined.
    """

    fname = "launchers.json"

    # This is my class that helps me to define the class.
    def __init__(self):
        super().__init__()
        self.launch_map = {}
        self.load_launchers()

    intro = "Welcome to MyShell Type help or ? to list commands.\n"
    prompt = "(my shell) "

    # My alias definition is done here :
    aliases = {
        "quit": "exit",
        "q": "exit",
        "hello": "greet",
        "sum": "add",
        "sub": "subtract",
        "mul": "multiply",
        "div": "division",
        "cls": "clear",
    }

    def save_launcher(self):
        """
        - This is a helper function
        1. The function is used to save the launch_map dictionary content into my launchers.json
        """
        with open("launchers.json", "w", encoding="utf-8") as fp:
            json.dump(self.launch_map, fp, indent=4)

    def load_launchers(self):
        """
        - This is a helper function
        1. The function is used to load the json's information into the dictionary format
        """
        if os.path.exists(self.fname):
            with open("launchers.json", "r", encoding="utf-8") as fp:
                self.launch_map = json.load(fp)
        else:
            print("The launcher is not loaded properly!")
            loaded = [self.launch_map]
            with open(self.fname, "w", encoding="utf-8") as f:
                json.dump(loaded, f)

    def default(self, line):
        """
        Default commands used to notify the user that the command
        they have typed are not within the same command.
        """
        print(f"Unknown command: {line!r}. Type 'help' to list commands.")

    def emptyline(self):
        """
        empty line used to redirect to last command. In our case
        overrided to do nothing.
        """

    def precmd(self, line):
        """
        Precmd for aliases definition
        It simply rewrites the user-input

        1. We split the user input into 2
            a) One is for the actual command the other is for arguments
        2. cmd_name it extracts the command name
        3. For consistent parsing we do actually create we create logic.
            a) Where if there is argument we store them
            b) If there is no argument we just create a space.
        """
        parts = line.strip().split(maxsplit=1)
        if not parts:
            return line
        cmd_name = parts[0]
        rest = parts[1] if len(parts) > 1 else " "
        if cmd_name in self.aliases:
            cmd_name = self.aliases[cmd_name]  # Re-writes the actual command value.
        return f"{cmd_name} {rest}".strip()

    def do_add(self, arg):
        """
        Welcome user, Follow are the process that do occur in addtion.
        1. Getting input using shlex.split
        2. Storing numbers in a list as float values
        3. except ValueError if the numbers provided might have values that are not numbers
        """
        try:
            parts = shlex.split(arg)
            nums = [float(p) for p in parts]
        except ValueError:
            print("Error: all arguments must be numbers")
            return
        total = sum(nums)
        print(f"Total = {total}")

    def do_subtract(self, arg):
        """
        Welcome user, Follow are the process that do occur in subtract.
        1. Getting the input using shlex.split
        2. Storing them as a list. Float values
        3. Running error and Exception handling
        4. Initializing our first element into an another varible called as result
        5. Running loop from the second element and subtract the upcoming elements
        """
        try:
            parts = shlex.split(arg)
            nums = [float(p) for p in parts]
        except ValueError:
            print("Error: all arguments must be numbers")
            return
        if not nums:
            print("Error: no numbers are provided")
            return
        result = nums[0]
        for n in nums[1:]:
            result -= n
        print(f"Subtraction = {result}")

    def do_multiply(self, arg):
        """
        Welcome user, Follow are the process that do occur in multiplication.
        1. Getting the input using shlex.split
        2. Storing them as a list. Float values
        3. Running error and Exception handling
        4. Initializing our first element into an another varible called as result
        5. Running loop from the second element and multiply the upcoming elements
        """
        try:
            parts = shlex.split(arg)
            nums = [float(p) for p in parts]
        except ValueError:
            print("Error: all arguments must be numbers")
            return
        if not nums:
            print("Error: no numbers are provided")
            return
        result = nums[0]
        for n in nums[1:]:
            result *= n
        print(f"Multiplication = {result}")

    def do_division(self, arg):
        """
        Welcome user, Follow are the process that do occur in divsion.
        1. We are getting the input and spliting them and storing in a variable called parts.
        2. Assigning the values we have fixed in parts to nums and float list.
        3. Doing the error handling and exception handling.
        4. Checking whether the list only has 2 elements
        5. Sorting the list and assigning to the divmod function
        6. Printing the results.
        """
        try:
            parts = shlex.split(arg)
            nums = [float(p) for p in parts]
        except ValueError:
            print("Error: all arguments must be numbers")
            return
        if not nums:
            print("Error: no numbers are provided")
            return
        nums_length = len(nums)
        if nums_length > 2:
            print("This is division you cannot have more than one divident and divisor")
            return
        stream_lined = sorted(nums)
        # Buil-in python function called divmod
        # Divedend - 1st argument Divisor - 2nd argument
        q, r = divmod(stream_lined[1], stream_lined[0])
        print("Quotient: ", q)
        print("Remainder: ", r)

    def do_greet(self, arg):
        """
        Greet the user!
        Says hello!!
        """
        name = arg.strip() or "stranger"
        print(f"Hello, {name}")

    def help_greet(self):
        """
        This is an helper function for greet
        """
        print("greet Viswa")
        print(" Prints a friendly greeting.")
        print(" Example: greet Alice")

    def do_exit(self, _arg):
        """
        This method is used to exit the shell
        """
        print("Goodbye! Partner")
        return True

    def do_help(self, arg):
        """
        This method keeps default behaviour, but show a tiny guide when no arg is initiated
        """
        if arg:
            return super().do_help(arg)
        super().do_help(arg)
        print()
        print("Basics:")
        print("     - Use 'help' or '?' to list commands.")
        print("     - Use 'help <command>' for details")
        print("     - Arguments supports quotes (via shlex).")

    def do_clear(self, _arg):
        """
        Clear is used to clean my terminal
        """
        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")

    def do_create_path(self, arg):
        """
        Create a new launch entry.
        1. Obtaining the input and storing them as parts
        2. Checking the length of the input
            2.1 If the input length is greater than 2.
            2.2 Checking whether the given input are even_number why because we need to know that there are equal number of key-value pair.
        3. We run a loop which runs from 0 to end of of our input list
            3.1 When inside the loop we are checking whether the path is valid or not if not valid the loop to insert path is stopped completely.
            3.2 If loop doesn't return we are inserting the values into our dictionary map
        """
        try:
            parts = shlex.split(arg)
        except ValueError as e:
            print(f"Parse error: {e}")
            return
        # print(parts)
        in_len = len(parts)

        if in_len < 2:
            print("Error: at least one key-path pair is required")
            return
        if in_len % 2 != 0:
            print("Irregular Input!")
            return
        for i in range(0, in_len - 1, 2):
            if not os.path.isfile(parts[i + 1]):
                return
        for i in range(0, in_len - 1, 2):
            self.launch_map[parts[i]] = parts[i + 1]

        self.save_launcher()

    def do_run(self, arg):
        """
        Checking the and running the file.
        1. This function is used to check whether my file exists or not.
        2. If the file exists then the shell opens that particular file,
        3. else it says path does not exists
        How it does :
            Checks whether the given key value is within the path dict or not.
            - path dictionary is defined based on user's definiton
        """
        key = arg.replace('"', "")
        path = self.launch_map.get(key)
        # print(key)
        # print(self.launch_map)
        # print(path)
        # print(f"Debug: Looking for '{key}' in {list(self.launch_map.keys())}")
        if key in self.launch_map:
            # print(self.launch_map)
            print("Path exists ✅")
            os.startfile(path)
        else:
            # print(self.launch_map)
            print("Path does not exist ❌")


if __name__ == "__main__":
    shell = MyShell()
    shell.cmdloop()
