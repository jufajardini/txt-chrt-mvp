import argparse

"""
- read file -- done
- interpret grammar
    - define grammar
- save to data structure
    - define data structure
- use data structure to generate diagram
- save to file
"""

def read_file(file_name: str) -> str:

    print("Reading file")
    try:
        with open(file_name, "rt") as f:
            return f.read()
    except:
        print("Error opening/reading diagram.txt file")

def main() -> None:
    global args

    parser = argparse.ArgumentParser(description="Convert a diagram text definition into a diagram")
    parser.add_argument("-d", dest="definition")
    args = parser.parse_args()

    diagram_definition = read_file(args.definition)
    print(diagram_definition)

if __name__ == "__main__":
    main()

