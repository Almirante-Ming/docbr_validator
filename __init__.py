"""cpf_br -- validate and generate Brazilian CPF and CNPJ numbers. No dependencies."""
from . import cnpj
from .cpf import check_digits, digits, format_cpf, generate, generate_invalid, validate

__all__ = ['cnpj', 'check_digits', 'digits', 'format_cpf', 'generate', 'generate_invalid', 'validate']
__version__ = '1.1.0'
