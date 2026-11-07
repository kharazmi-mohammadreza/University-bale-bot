"""Logging utilities."""
import logging

def get_logger(name: str = "helpdesk-bot") -> logging.Logger:
    return logging.getLogger(name)