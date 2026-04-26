import re
import sys
import os

import merm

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
        print("Usage: python merm_to_png.py <input.md> [output_dir] [theme]")
        sys.exit(1)

    input_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else '.'
    theme = sys.argv[3] if len(sys.argv) > 3 else 'default'

    diagrams = extract_mermaid_diagrams(input_file)
    if not diagrams:
        print("No Mermaid diagrams found in file", file=sys.stderr)
        sys.exit(1)

    os.makedirs(output_dir, exist_ok=True)

    base_name = os.path.splitext(os.path.basename(input_file))[0]

    for i, diagram_code in enumerate(diagrams, 1):
        output_file = os.path.join(output_dir, f"{base_name}_{i}.png")

        try:
            merm.render_to_file(diagram_code, output_file, theme=theme)
            print(f"Saved to {output_file} (theme: {theme})")
        except Exception as e:
            print(f"Error rendering diagram {i}: {e}", file=sys.stderr)

if __name__ == '__main__':
    main()