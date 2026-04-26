# Mermaid Diagram Exporter

A comparison of Python libraries for rendering Mermaid diagrams to PNG.

## Libraries Tested

| Library | Type | Dependencies | Offline | Speed (6 diagrams) |
|---------|------|--------------|---------|-------------------|
| **mermaid-py** | API wrapper | requests | No (uses mermaid.live API) | ~3.9s |
| **merm** | Pure Python | cairosvg, pillow | Yes | ~0.86s |

## Installation

```bash
python3 -m venv venv
source venv/bin/activate

# For mermaid-py
pip install mermaid-py

# For merm
pip install merm cairosvg pillow
```

## Usage

### mermaid-py (online API)

```bash
python mermaid_to_png.py <input.md> [output_dir]
```

### merm (pure Python)

```bash
python merm_to_png.py <input.md> [output_dir] [theme]
```

**Themes:** default, dark, forest, neutral

## Test Results

**Test file:** `diagrams.md` with 6 diagrams (flowchart, sequence, class, ER, + 2 sub-diagrams)

**Speed (6 diagrams):**
- merm: 0.86s
- mermaid-py: 3.9s
- **Winner: merm** (353% faster)

**File sizes (6 diagrams):**
| Diagram | merm | mermaid-py |
|---------|------|------------|
| Flowchart | 43KB | 31KB |
| Sequence | 14KB | 27KB |
| Class | 14KB | 21KB |
| ER | 24KB | 50KB |
| Sub-diagram 1 | 4KB | 5KB |
| Sub-diagram 2 | 15KB | 11KB |
| **Total** | **111KB** | **142KB** |
| **Winner: merm** (27.6% smaller) | | |

## File Structure

```
.
├── diagrams.md           # Consolidated Mermaid diagrams
├── mermaid_to_png.py     # Script using mermaid-py
├── merm_to_png.py        # Script using merm
├── merm/                 # PNGs rendered by merm
├── mermaid/              # PNGs rendered by mermaid-py
└── venv/                 # Python virtual environment
```

## Notes

- merm supports multiple output formats (SVG, PNG) and themes
- mermaid-py requires internet connection (uses mermaid.live API)
- Both scripts handle multiple diagrams per markdown file
- merm is ~4.5x faster but requires cairosvg for PNG output