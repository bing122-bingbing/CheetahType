import sys

variables = {}

def eval_value(value):
    value = value.strip()

    if value.startswith('"') and value.endswith('"'):
        return value[1:-1]

    if value == "true":
        return True

    if value == "false":
        return False

    if value == "null":
        return None

    try:
        return int(value)
    except:
        pass

    try:
        return float(value)
    except:
        pass

    if value.startswith("[") and value.endswith("]"):
        items = value[1:-1].split(",")
        return [eval_value(i.strip()) for i in items if i.strip()]

    return variables.get(value, value)

def run(code):
    lines = code.splitlines()

    inside_program = False

    for line_no, line in enumerate(lines, 1):

        line = line.strip()

        if not line:
            continue

        if line == "<CHEET>":
            inside_program = True
            continue

        if not inside_program:
            continue

        if line == "tail":
            break

        if line == "sprint":
            continue

        try:

            if line.startswith("text "):
                name, value = line[5:].split("=", 1)
                variables[name.strip()] = str(eval_value(value))

            elif line.startswith("num "):
                name, value = line[4:].split("=", 1)
                variables[name.strip()] = int(eval_value(value))

            elif line.startswith("dec "):
                name, value = line[4:].split("=", 1)
                variables[name.strip()] = float(eval_value(value))

            elif line.startswith("flag "):
                name, value = line[5:].split("=", 1)
                variables[name.strip()] = bool(eval_value(value))

            elif line.startswith("list "):
                name, value = line[5:].split("=", 1)
                variables[name.strip()] = eval_value(value)

            elif line.startswith("roar "):
                value = line[5:]
                print(eval_value(value))

            elif line.startswith("scan "):
                name = line[5:].strip()
                variables[name] = input("> ")

            else:
                print(
                    f"[Line {line_no}] Unknown keyword: {line}"
                )

        except Exception as e:
            print(
                f"[Line {line_no}] Error: {e}"
            )

if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage:")
        print("python interpreter.py program.cht")
        sys.exit(0)

    with open(sys.argv[1], "r", encoding="utf-8") as f:
        code = f.read()

    run(code)