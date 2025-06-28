# Setting up Pre-commit for Project

A "pre-commit" is a term used in software development to refer to a specific type of hook or script that is executed automatically before a version control system (VCS) commit operation. Pre-commit hooks are commonly used in the context of version control systems like Git.

Here's why pre-commit hooks are needed and their importance in the software development process:

1. **Code Quality and Consistency**: Pre-commit hooks help ensure that the code committed to the version control repository adheres to certain quality and coding standards. They can check for issues like code style violations, linting errors, or even simple things like ensuring that there are no trailing white spaces.

2. **Error Prevention**: By catching issues early in the development process, pre-commit hooks can prevent the introduction of defects or errors into the codebase. This helps maintain a high level of code quality and reduces the need for bug fixes in the future.

3. **Enforcing Coding Standards**: Pre-commit hooks can enforce coding standards and conventions specific to a project or organization. This ensures that all team members follow the same set of rules, leading to more consistent and maintainable code.

4. **Security**: Pre-commit hooks can check for known security vulnerabilities or sensitive information (e.g., API keys) before code is committed. This can help prevent security breaches or data leaks.

5. **Automated Testing**: Pre-commit hooks can include automated tests, such as unit tests or integration tests, to ensure that the code changes do not introduce new regressions. This is especially important in a continuous integration (CI) or continuous delivery (CD) workflow.

6. **Documentation**: Pre-commit hooks can verify that documentation is up to date or that documentation changes are included with code changes. This helps in maintaining accurate and comprehensive documentation.

7. **Policy Compliance**: They can enforce company policies or legal requirements, such as license checks to ensure that all code contributions comply with licensing agreements.

8. **Improved Collaboration**: By catching issues early, pre-commit hooks can improve collaboration among team members. Contributors can be more confident that their changes will not break the build or violate coding standards.

Pre-commit hooks can be configured in the `.git/hooks/pre-commit` file in Git or in the corresponding hooks directory of other version control systems. They are typically scripts or commands that run automatically when you attempt to commit your changes. If any issues are detected, the commit is rejected, and you are required to address the issues before proceeding with the commit.

Overall, pre-commit hooks are an essential part of a robust version control workflow, ensuring code quality, consistency, and compliance with project-specific standards and policies. They promote better software development practices and help maintain a stable and maintainable codebase.
## Prerequisites

- Python and pip installed on your system.
- A Django project.

## Installation

1. **Install Pre-commit**:

   If you haven't already installed pre-commit, you can do so with pip:

   ```bash
   pip install pre-commit
   ```

2. Before git commit, run below commnad:
    ```bash
   poetry run --directory backend pre-commit run --all-files
    ```


# Hooks
### Hook: check-added-large-files
- Description: Checks for large added files (greater than 1024 KB).
- Usage: Helps prevent large files from being added to the repository.

### Hook: check-ast
- Description: Checks for Python syntax tree issues.
- Usage: Identifies potential issues in Python code using syntax tree analysis.

### Hook: check-builtin-literals
- Description: Checks for common literals like `None`, `True`, and `False`.
- Usage: Ensures consistent use of literals in code.

### Hook: check-docstring-first
- Description: Ensures that docstrings come before code.
- Usage: Enforces docstring conventions in Python files.

### Hook: check-executables-have-shebangs
- Description: Checks that executable files have shebangs.
- Usage: Verifies that executable scripts have shebangs for correct interpretation.

### Hook: check-json
- Description: Validates JSON files.
- Usage: Ensures the correctness of JSON files.

### Hook: check-byte-order-marker
- Description: Checks for byte order markers in text files.
- Usage: Detects byte order markers in text files.

### Hook: check-case-conflict
- Description: Checks for filename case conflicts on case-insensitive file systems.
- Usage: Identifies potential filename conflicts due to case insensitivity.

### Hook: check-merge-conflict
- Description: Checks for Git merge conflict markers.
- Usage: Detects merge conflict markers in files.

### Hook: check-symlinks
- Description: Checks for symlinks that point to non-existent files.
- Usage: Identifies broken symlinks.

### Hook: detect-private-key
- Description: Detects private keys in files.
- Usage: Scans for potential private keys in files.

### Hook: destroyed-symlinks
- Description: Checks for destroyed symlinks.
- Usage: Identifies and reports destroyed symlinks.

### Hook: detect-aws-credentials
- Description: Detects AWS credentials with the option to allow missing credentials.
- Usage: Scans for AWS credentials and allows the option to exclude missing credentials.

### Hook: mixed-line-ending
- Description: Checks and fixes line endings, converting them to LF.
- Usage: Ensures consistent line endings (LF) in text files.

### Hook: check-yaml
- Description: Checks if YAML files are correctly formatted.
- Usage: Enforces proper formatting of YAML files.

### Hook: end-of-file-fixer
- Description: Ensures that files end with a newline character.
- Usage: Adds a newline character at the end of files if missing.

### Hook: trailing-whitespace
- Description: Checks for trailing whitespace at the end of lines.
- Usage: Identifies and removes trailing whitespace in files.

### Hook: debug-statements
- Description: Detects common debug statements like 'print' and 'pdb'.
- Usage: Helps identify and remove debug statements in code.

### Hook: requirements-txt-fixer
- Description: Auto-formats 'requirements.txt' files.
- Usage: Automatically formats 'requirements.txt' files for consistency.

## `asottile/reorder-python-imports` - `reorder-python-imports`
### Hook: reorder-python-imports
- Description: Runs the reorder-python-imports tool with specific arguments (Python 3.8+ and adds import for future annotations).
- Usage: Reorders and organizes Python imports, including support for Python 3.8+ and future annotations.

## `ambv/black` - `black`
### Hook: black
- Description: Configure Black code formatter.
- Usage: Configures the Black code formatter for consistent code formatting.
