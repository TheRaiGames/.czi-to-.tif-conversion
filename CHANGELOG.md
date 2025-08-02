# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-01-XX

### Added
- Initial release of CZI to TIF Converter
- GUI application with tkinter interface
- Batch conversion of CZI files to TIF format
- Progress tracking with real-time status updates
- Detailed logging system
- Automatic dependency installation via batch file
- Support for multi-dimensional CZI data
- Error handling and graceful failure recovery
- Windows batch file launcher (`run_converter.bat`)
- Setup verification tool (`test_setup.py`)
- Comprehensive documentation and quick start guide

### Features
- **File Support**: CZI to TIF conversion
- **Interface**: User-friendly GUI with folder selection
- **Processing**: Handles 2D, 3D, and higher-dimensional image data
- **Automation**: Auto-creates output directories
- **Logging**: Real-time conversion progress and error reporting
- **Dependencies**: Automatic package management

### Technical Details
- **Language**: Python 3.7+
- **Dependencies**: czifile, tifffile, numpy, tkinter
- **Platform**: Windows (tested on Windows 10/11)
- **Architecture**: Single-file executable with GUI

### Documentation
- Complete README with installation and usage instructions
- Troubleshooting guide
- Quick start reference
- Setup verification tools