import re
import sys
import os

from mermaid import Mermaid

def extract_mermaid_diagrams(md_file):
    with open(md_file, 'r') as f:
        content = f.read()

    diagrams = []

    pattern = r'```mermaid\s*(.*?)\s*```'
    matches = re.findall(pattern, content, re.DOTALL)
    diagrams.extend(match.strip() for match in matches)

    pattern = r'<mermaid>(.*?)</mermaid>'
    matches = re.findall(pattern, content, re.DOTALL)
    diagrams.extend(match.strip() for match in matches)

    return diagrams

def main():
    if len(sys.argv) < 2:
        print("Usage: python mermaid_to_png.py <input.md> [output_dir]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else '.'

    diagrams = extract_mermaid_diagrams(input_file)
    if not diagrams:
        print("No Mermaid diagrams found in file", file=sys.stderr)
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    base_name = os.path.splitext(os.path.basename(input_file))[0]

    for i, diagram_code in enumerate(diagrams, 1):
        output_file = os.path.join(output_dir, f"{base_name}_{i}.png")

        try:
            mermaid = Mermaid(diagram_code)
            mermaid.to_png(output_file)
            print(f"Saved to {output_file}")
        except Exception as e:
            print(f"Error rendering diagram {i}: {e}", file=sys.stderr)

if __name__ == '__main__':
    main()