# Installation Guide

## System Requirements

- **Operating System**: Windows 10 or later
- **Python**: Version 3.7 or later
- **Memory**: At least 4GB RAM (8GB recommended for large images)
- **Storage**: 100MB for application + space for converted files
- **Internet**: Required for initial setup (dependency installation)

## Quick Installation

### Option 1: Automatic Installation (Recommended)

1. **Download** the repository files
2. **Double-click** `run_converter.bat`
3. **Wait** for automatic dependency installation
4. **Start converting** your files!

The batch file will automatically:
- Check Python installation
- Install required packages
- Launch the application

### Option 2: Manual Installation

```bash
# Clone or download the repository
git clone https://github.com/your-username/CZI_TIF_converter.git
cd CZI_TIF_converter

# Install dependencies
pip install -r requirements.txt

# Run the application
python czi_to_tif_converter.py
```

## Detailed Setup Steps

### 1. Python Installation

If Python is not installed:

1. **Download** Python from [python.org](https://www.python.org/downloads/)
2. **Run** the installer
3. **✅ Check** "Add Python to PATH" during installation
4. **Restart** your computer after installation

### 2. Verify Installation

Run the setup test to verify everything is working:

```bash
# Double-click test_setup.bat
# OR run manually:
python test_setup.py
```

Expected output:
```
✅ Python Version: PASS
✅ Package Imports: PASS  
✅ File Permissions: PASS
🎉 All tests passed!
```

### 3. Dependency Details

The application requires these Python packages:

- **czifile** (≥2019.7.2): Reading CZI files
- **tifffile** (≥2023.4.12): Writing TIFF files
- **numpy** (≥1.21.0): Array processing
- **tkinter**: GUI framework (included with Python)

## Troubleshooting Installation

### Python Not Found
```
ERROR: Python is not installed or not in PATH
```
**Solution**: Install Python from python.org and ensure "Add to PATH" is checked

### Permission Errors
```
ERROR: Failed to install required packages
```
**Solution**: 
- Run as Administrator (right-click → "Run as administrator")
- Or install packages manually: `pip install czifile tifffile numpy`

### Package Installation Fails
```
ERROR: Could not find a version that satisfies the requirement
```
**Solution**:
- Check internet connection
- Update pip: `python -m pip install --upgrade pip`
- Try alternative installation: `pip install --user czifile tifffile numpy`

### Import Errors
```
ModuleNotFoundError: No module named 'czifile'
```
**Solution**:
- Verify installation: `pip list | findstr czifile`
- Reinstall: `pip uninstall czifile && pip install czifile`
- Check Python version compatibility

## Advanced Installation

### Virtual Environment (Optional)

For isolated installation:

```bash
# Create virtual environment
python -m venv czi_converter_env

# Activate environment
czi_converter_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run application
python czi_to_tif_converter.py
```

### Development Installation

For developers wanting to contribute:

```bash
# Clone repository
git clone https://github.com/your-username/CZI_TIF_converter.git
cd CZI_TIF_converter

# Install in development mode
pip install -e .

# Install development dependencies (if available)
pip install -r requirements-dev.txt
```

## Verification

After installation, verify everything works:

1. **Run setup test**: `test_setup.bat`
2. **Test with sample**: Use files in `TestImage/` folder
3. **Check logs**: Review any error messages
4. **Test GUI**: Ensure application launches properly

## Next Steps

After successful installation:

1. **Read** the [Quick Start Guide](QUICK_START.txt)
2. **Review** the main [README](../README.md)
3. **Test** with your CZI files
4. **Report issues** on GitHub if you encounter problems

---

Still having issues? [Create an issue](https://github.com/your-username/CZI_TIF_converter/issues) with:
- Error messages
- Your system information
- Steps you've tried