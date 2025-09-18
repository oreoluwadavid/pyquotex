# Agent Instructions

This file provides instructions for AI agents working on this repository.

## Development Setup

This project uses Poetry for dependency management. However, a `requirements.txt` file is also provided for convenience.

To set up the development environment, follow these steps:

1.  Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```
2.  Install Playwright browsers:
    ```bash
    playwright install
    ```
    If you encounter issues, you may need to install system dependencies first:
    ```bash
    playwright install-deps
    playwright install
    ```

## Running the Application

The main application is `app.py`. It provides a CLI for interacting with the `pyquotex` library. You can see the available commands by running:

```bash
python app.py --help
```

## Credentials

To run the application, you need to provide your Quotex credentials. You can do this in two ways:

1.  **Environment Variables (Recommended for non-interactive use):**
    Set the `QUOTEX_EMAIL` and `QUOTEX_PASSWORD` environment variables.
    ```bash
    export QUOTEX_EMAIL="your-email@example.com"
    export QUOTEX_PASSWORD="your-password"
    ```
2.  **Interactive Prompt:**
    If you run the application without setting the environment variables, it will prompt you to enter your credentials interactively. This will create a `settings/config.ini` file.

## Code Style

Please follow the existing code style. We use Black for code formatting.

## Commits

Please write clear and descriptive commit messages. Follow the conventional commit format if possible.

## Testing

Before submitting changes, please test them thoroughly. You can use the `app.py` CLI for manual testing.
