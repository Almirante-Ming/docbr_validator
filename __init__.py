"""cpf_br -- validate and generate Brazilian CPF numbers. No dependencies."""
from .cpf import check_digits, digits, format_cpf, generate, generate_invalid, validate

__all__ = ['check_digits', 'digits', 'format_cpf', 'generate', 'generate_invalid', 'validate']
__version__ = '1.0.0'
