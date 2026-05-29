# Contributing to CodeSnippet Vault Pro

Thank you for your interest in contributing to CodeSnippet Vault Pro! We welcome contributions from the community.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/codesnippet-vault-pro.git`
3. Create a virtual environment: `python -m venv venv`
4. Activate the virtual environment:
   - Linux/macOS: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
5. Install dependencies: `pip install -r requirements.txt`
6. Install dev dependencies: `pip install -e ".[dev]"`

## Development Workflow

1. Create a new branch for your feature:
   ```bash
   git checkout -b feat/your-feature-name
   ```

2. Make your changes and ensure tests pass:
   ```bash
   pytest
   ```

3. Run linting:
   ```bash
   black codesnippet_vault_pro tests
   flake8 codesnippet_vault_pro tests
   mypy codesnippet_vault_pro
   ```

4. Commit your changes using conventional commits:
   ```bash
   git commit -m "feat: add new feature"
   ```

5. Push to your fork:
   ```bash
   git push origin feat/your-feature-name
   ```

6. Create a Pull Request

## Commit Message Convention

We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` - New features
- `fix:` - Bug fixes
- `docs:` - Documentation changes
- `refactor:` - Code refactoring
- `test:` - Test-related changes
- `chore:` - Build/tooling changes

## Code Style

- Follow PEP 8 guidelines
- Use Black for code formatting
- Use type hints where appropriate
- Write docstrings for public functions and classes

## Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for high test coverage

## Reporting Issues

When reporting issues, please include:

- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)

## Questions?

Feel free to open an issue for questions or join our discussions.

Thank you for contributing! 🎉
