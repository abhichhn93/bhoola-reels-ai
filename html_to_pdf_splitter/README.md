# HTML to PDF Splitter

A Python utility to convert large HTML files to PDF and split them into smaller PDFs for AI model processing.

## Features

- Convert HTML files to PDF with proper formatting
- Split large PDFs into configurable number of smaller PDFs
- Maintain page quality and layout
- Command-line interface for easy usage

## Requirements

- Python 3.7+
- wkhtmltopdf (system dependency)

## Installation

1. **Install wkhtmltopdf** (required for HTML to PDF conversion):

   **On macOS:**
   ```bash
   brew install wkhtmltopdf
   ```

   **On Ubuntu/Debian:**
   ```bash
   sudo apt-get install wkhtmltopdf
   ```

   **On Windows:**
   Download from: https://wkhtmltopdf.org/downloads.html

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage
```bash
python html_to_pdf_splitter.py your_file.html
```

### Advanced Usage
```bash
python html_to_pdf_splitter.py your_file.html -o output_folder -n 15
```

### Command Line Options

- `html_file`: Path to the HTML file (required)
- `-o, --output`: Output directory for PDFs (default: "output")
- `-n, --num-splits`: Number of PDFs to split into (default: 10)

## Example

```bash
# Convert large_document.html and split into 10 PDFs
python html_to_pdf_splitter.py large_document.html

# Convert and split into 15 PDFs, save to custom folder
python html_to_pdf_splitter.py large_document.html -o my_pdfs -n 15
```

## Output

The script will create:
1. A complete PDF version of your HTML file
2. Multiple smaller PDFs (e.g., `document_part_01.pdf`, `document_part_02.pdf`, etc.)

## For AI Model Processing

The generated smaller PDFs are optimized for:
- Text extraction and analysis
- Content chunking for large language models
- Parallel processing across multiple AI services
- Reduced memory usage during processing

## Troubleshooting

1. **wkhtmltopdf not found**: Make sure wkhtmltopdf is installed and in your PATH
2. **Permission errors**: Ensure you have write permissions to the output directory
3. **Large files**: For very large HTML files, consider increasing system memory or reducing the number of splits
