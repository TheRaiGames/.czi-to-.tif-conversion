# CZI to TIF Converter

![Python](https://img.shields.io/badge/python-v3.7+-blue.svg)
![Platform](https://img.shields.io/badge/platform-windows-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A Windows application to convert Carl Zeiss Image (.czi) files to TIFF (.tif) format.

## Purpose

Convert CZI microscopy images to the widely supported TIFF format for easier sharing and analysis.

## Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Requirements](#requirements)
- [Usage Instructions](#usage-instructions)
- [Supported File Types](#supported-file-types)
- [Troubleshooting](#troubleshooting)
- [Technical Details](#technical-details)
- [Contributing](#contributing)
- [License](#license)
- [Development Approach](#development-approach)
- [Support](#support)

## Features

- GUI interface with folder selection
- Batch conversion of multiple CZI files
- Progress tracking and logging
- Error handling for failed conversions

## Quick Start

1. Download this repository
2. Double-click `run_converter.bat` 
3. Select input folder containing .czi files
4. Select output folder for .tif files
5. Click "Convert CZI to TIF"

See [Installation Guide](docs/INSTALLATION.md) for detailed setup instructions.

## Requirements

- Windows 10/11
- Python 3.7 or later
- Internet connection (for initial setup)

The batch file automatically checks Python installation, installs required packages, and starts the application.

## Manual Installation

```bash
pip install -r requirements.txt
python czi_to_tif_converter.py
```

## Usage Instructions

1. Run `run_converter.bat`
2. Select input folder containing .czi files
3. Select output folder for .tif files
4. Click "Convert CZI to TIF"
5. Monitor progress in the log area
6. Find converted files in the output folder

## Supported File Types

- Input: .czi (Carl Zeiss Image files)
- Output: .tif/.tiff (Tagged Image File Format)

## Technical Details

- Handles 2D, 3D, and multi-dimensional CZI data
- Preserves time series, Z-stacks, and multi-channel information
- Provides error messages for troubleshooting
- Continues processing if individual files fail

## Troubleshooting

**Python not found**: Install Python from [python.org](https://www.python.org/) and ensure "Add Python to PATH" is checked.

**Package installation fails**: Check internet connection or run as administrator.

**No CZI files found**: Verify folder contains .czi files with correct extension.

**Conversion errors**: Check log messages and ensure write permissions to output folder.

## Dependencies

- czifile: Reading CZI files
- tifffile: Writing TIFF files  
- numpy: Array processing
- tkinter: GUI framework

## Contributing

Contributions are welcome. Please create issues for bugs or feature requests, and submit pull requests for code changes.

### Setup

1. Fork and clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Test changes with `python test_setup.py`
4. Submit pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Development Approach

This application was developed using AI assistance tools. The author is not a professional programmer and relies on AI tools for coding.

**Tools used:**
- [Cursor IDE](https://cursor.sh/) - AI-powered code editor
- [Claude-4-Sonnet](https://anthropic.com/) - AI assistant for code generation

## Acknowledgments

- [Anthropic Claude](https://anthropic.com/) - AI assistance
- [Cursor](https://cursor.sh/) - Development environment
- [czifile](https://github.com/cgohlke/czifile) and [tifffile](https://github.com/cgohlke/tifffile) libraries

## Support

For issues:

1. Check the troubleshooting section above
2. Review log output for error messages
3. Create a GitHub issue with error details and system information

---

*Created using AI assistance for the scientific community*