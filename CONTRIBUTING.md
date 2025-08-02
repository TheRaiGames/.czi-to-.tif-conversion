# Contributing to CZI to TIF Converter

Thank you for your interest in contributing to the CZI to TIF Converter! This document provides guidelines and information for contributors.

## 🤝 How to Contribute

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title** describing the issue
- **Detailed description** of the problem
- **Steps to reproduce** the issue
- **Expected vs actual behavior**
- **System information** (Windows version, Python version)
- **Error messages** and log output
- **Sample files** (if applicable and shareable)

### Suggesting Features

Feature requests are welcome! Please include:

- **Clear description** of the proposed feature
- **Use case** explaining why it would be useful
- **Proposed implementation** (if you have ideas)
- **Alternatives considered**

### Code Contributions

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Make** your changes
4. **Test** thoroughly
5. **Commit** with clear messages
6. **Push** to your branch
7. **Open** a Pull Request

## 🔧 Development Setup

### Prerequisites

- Python 3.7 or later
- Git
- Text editor or IDE

### Local Development

```bash
# Fork and clone the repository
git clone https://github.com/your-username/CZI_TIF_converter.git
cd CZI_TIF_converter

# Install dependencies
pip install -r requirements.txt

# Run tests
python test_setup.py

# Test the application
python czi_to_tif_converter.py
```

### Project Structure

```
CZI_TIF_converter/
├── czi_to_tif_converter.py    # Main application
├── run_converter.bat          # Windows launcher
├── test_setup.py             # Setup verification
├── requirements.txt          # Dependencies
├── docs/                     # Documentation
│   ├── INSTALLATION.md      # Install guide
│   └── QUICK_START.txt      # Quick reference
├── TestImage/               # Sample test files
└── README.md               # Main documentation
```

## 📝 Coding Standards

### Python Style

- Follow **PEP 8** style guidelines
- Use **descriptive variable names**
- Add **docstrings** for functions and classes
- Include **type hints** where appropriate
- Keep **line length** under 100 characters

### Code Quality

- **Test your changes** thoroughly
- **Handle exceptions** gracefully
- **Add logging** for important operations
- **Validate inputs** before processing
- **Use meaningful commit messages**

### Example Code Style

```python
def convert_czi_to_tif(czi_path: Path, output_path: Path) -> bool:
    """
    Convert a single CZI file to TIF format.
    
    Args:
        czi_path: Path to the input CZI file
        output_path: Directory path for output TIF file
        
    Returns:
        bool: True if conversion successful, False otherwise
        
    Raises:
        ValueError: If input file is invalid
        IOError: If file operations fail
    """
    try:
        # Implementation here
        return True
    except Exception as e:
        logger.error(f"Conversion failed: {e}")
        return False
```

## 🧪 Testing

### Running Tests

```bash
# Setup verification
python test_setup.py

# Manual testing with sample file
python czi_to_tif_converter.py
# Test with files in TestImage/ folder
```

### Test Coverage

When adding new features, please include:

- **Unit tests** for core functions
- **Integration tests** for workflows
- **Error handling tests** for edge cases
- **Documentation updates**

### Test Files

- Use the provided test images in `TestImage/`
- Don't commit large test files to the repository
- Document any special test requirements

## 📚 Documentation

### Documentation Standards

- Update **README.md** for user-facing changes
- Update **CHANGELOG.md** for all changes
- Add **inline comments** for complex code
- Update **installation guide** for new requirements

### Documentation Files

- `README.md`: Main project documentation
- `docs/INSTALLATION.md`: Installation instructions
- `docs/QUICK_START.txt`: Quick reference
- `CHANGELOG.md`: Version history

## 🚀 Pull Request Process

### Before Submitting

1. **Test** your changes thoroughly
2. **Update** documentation if needed
3. **Check** code style and formatting
4. **Verify** no breaking changes
5. **Update** CHANGELOG.md

### Pull Request Description

Include:

- **Summary** of changes
- **Motivation** for the changes
- **Testing** performed
- **Breaking changes** (if any)
- **Related issues** (if applicable)

### Review Process

- Maintainers will review your PR
- Address any feedback or requested changes
- Keep the PR updated with main branch
- Be responsive to comments and suggestions

## 🎯 Development Priorities

### High Priority

- **Bug fixes** for existing functionality
- **Performance improvements**
- **Error handling** improvements
- **Documentation** enhancements

### Medium Priority

- **New file format** support
- **GUI improvements**
- **Cross-platform** compatibility
- **Command-line interface**

### Future Considerations

- **Advanced image processing** options
- **Batch optimization** features
- **Metadata preservation** enhancements
- **Plugin architecture**

## ❓ Questions and Support

### Getting Help

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and general discussion
- **Email**: For security issues or private matters

### Community Guidelines

- Be **respectful** and **constructive**
- Help others when you can
- Follow the **code of conduct**
- **Search existing issues** before posting new ones

## 📄 Legal

By contributing, you agree that your contributions will be licensed under the same MIT License that covers the project.

---

Thank you for contributing to the CZI to TIF Converter! 🎉