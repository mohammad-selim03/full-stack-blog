# Contributing to Django Blog

Thank you for considering contributing to this project! Here are some guidelines to help you get started.

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a new branch for your feature or bugfix
4. Make your changes
5. Run tests to ensure everything works
6. Commit your changes with clear commit messages
7. Push to your fork
8. Submit a pull request

## Development Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/blog-backend.git
cd blog-backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

## Code Style

- Follow PEP 8 guidelines
- Use Black for code formatting: `black .`
- Use flake8 for linting: `flake8 .`
- Write meaningful commit messages
- Add docstrings to functions and classes

## Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Run tests with: `pytest`
- Aim for good test coverage

## Pull Request Process

1. Update the README.md with details of changes if needed
2. Update documentation for any new features
3. Ensure all tests pass
4. Request review from maintainers
5. Address any feedback from reviewers

## Reporting Bugs

When reporting bugs, please include:
- Description of the bug
- Steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots if applicable
- Environment details (OS, Python version, etc.)

## Feature Requests

We welcome feature requests! Please:
- Check if the feature already exists
- Provide a clear description of the feature
- Explain why it would be useful
- Consider submitting a PR if you can implement it

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help others learn and grow

## Questions?

Feel free to open an issue for any questions or concerns.

Thank you for contributing! 🎉
