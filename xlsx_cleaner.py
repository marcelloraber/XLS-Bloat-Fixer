import zipfile
import os
import sys
import argparse

def clean_xlsx(source_file, target_file=None):
    """
    Removes bloated drawing files (shapes, images, etc.) from an XLSX file.
    This fixes the 'Object Bloat' issue where thousands of invisible shapes
    make the file hang or grow excessively large.
    """
    if not target_file:
        base, ext = os.path.splitext(source_file)
        target_file = f"{base}_fixed{ext}"

    # Empty drawing XML template
    empty_drawing = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<xdr:wsDr xmlns:xdr="http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing" '
        'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>'
    )

    try:
        with zipfile.ZipFile(source_file, 'r') as zin:
            with zipfile.ZipFile(target_file, 'w', compression=zipfile.ZIP_DEFLATED) as zout:
                for item in zin.infolist():
                    # Check if it's a drawing file
                    if item.filename.startswith('xl/drawings/') and item.filename.endswith('.xml'):
                        # If the drawing file is unusually large, replace it
                        # (Arbitrary threshold: 1MB uncompressed for a drawing XML is often a sign of bloat)
                        if item.file_size > 1024 * 1024:
                            print(f"Cleaning bloated drawing: {item.filename} ({item.file_size / 1024 / 1024:.2f} MB)")
                            zout.writestr(item.filename, empty_drawing)
                        else:
                            zout.writestr(item, zin.read(item.filename))
                    else:
                        # Copy everything else as is
                        zout.writestr(item, zin.read(item.filename))
        
        original_size = os.path.getsize(source_file)
        new_size = os.path.getsize(target_file)
        print(f"\nSuccess! Created: {target_file}")
        print(f"Original size: {original_size / 1024:.2f} KB")
        print(f"New size: {new_size / 1024:.2f} KB")
        print(f"Reduction: {((original_size - new_size) / original_size) * 100:.2f}%")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fix XLSX files with Object Bloat (invisible shapes/drawings).")
    parser.add_argument("input", help="The path to the corrupted/large XLSX file.")
    parser.add_argument("-o", "--output", help="The output path for the fixed file.")
    
    args = parser.parse_args()
    
    if os.path.exists(args.input):
        clean_xlsx(args.input, args.output)
    else:
        print(f"File not found: {args.input}")
