variables = {}

with open("programma.dots", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file if line.strip()]

i = 0

while i < len(lines):
    line = lines[i]

    if line == "DotScript.open":
        i += 1
        continue

    if line == "DotScript.close":
        break

    # Write()
    if line.startswith("Write("):
        text = line[line.find('"') + 1:line.rfind('"')]
        print(text)

    # Console.Write()
    elif line.startswith("Console.Write("):
        text = line[line.find('"') + 1:line.rfind('"')]
        print(text)

    # nome = Input("domanda")
    elif " = Input(" in line:
        var_name = line.split("=")[0].strip()

        start = line.find('"') + 1
        end = line.rfind('"')

        question = line[start:end]

        variables[var_name] = input(question + " ")

    # If
    elif line.startswith("If "):

        condition = line[3:line.find("[")].strip()

        left, right = condition.split("==")

        left = left.strip()

        right = right.strip().replace('"', "")

        if variables.get(left, "") == right:

            i += 1

            while i < len(lines) and lines[i] != "]":

                command = lines[i]

                if command.startswith("Write("):
                    text = command[
                        command.find('"') + 1:
                        command.rfind('"')
                    ]
                    print(text)

                elif command.startswith("Console.Write("):
                    text = command[
                        command.find('"') + 1:
                        command.rfind('"')
                    ]
                    print(text)

                i += 1

    i += 1
